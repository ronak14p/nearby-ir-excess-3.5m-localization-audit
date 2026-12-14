"""Recompute the census, ten-point image rubric and conditional yields offline."""

import csv, json, math
from collections import Counter
from pathlib import Path
from functools import lru_cache

if not __debug__:
    raise SystemExit("Enable Python assertions")
D = Path("data")
names = [
    "census_15_draws",
    "inside_three_arcsec",
    "forensic_survivors_s1_s13",
    "sample14_stage2_survivors",
    "benchmarks_and_rediscoveries",
]


def load():
    tables = []
    for name in names:
        with (D / (name + ".csv")).open() as f:
            tables.append(list(csv.DictReader(f)))
    return [*tables, json.loads((D / "receipts.json").read_text())]


def strict(r):
    return (
        float(r["parallax"]) > 3.33333334
        and float(r["parallax_over_error"]) > 10
        and 8 <= float(r["phot_g_mean_mag"]) <= 18
        and bool(r["bp_rp"])
    )


def score(r):
    pts = [abs(float(r["rho90"])) < 0.8]
    for b, cut, low, high in [("w3", 10, 9, 13), ("w4", 5, 14, 21)]:
        m = int(r[b + "_frames"])
        k = int(r[b + "_gt3"])
        assert 0 <= k <= m and m > 0
        a = float(r[b + "_amplitude"])
        radius = r[b + "_fit"]
        assert a >= 0 and bool(radius) == (a > 0)
        if radius:
            assert math.isclose(
                float(radius),
                math.hypot(float(r[b + "_east"]), float(r[b + "_north"])),
                abs_tol=1e-10,
            )
        pts.extend(
            [
                float(r[b + "snr"]) >= cut,
                2 * k >= m if b == "w3" else k >= 3,
                float(r[b + "_contrast"]) >= 5,
                float(r[b + "_free_r"]) < 3 and low <= float(r[b + "_fwhm"]) <= high,
            ]
        )
    pts.append(all(float(r[b + "_fit"] or "inf") < 2 for b in ["w3", "w4"]))
    return sum(pts)


def endpoint(n, k, target):
    # Solve Pr(X <= k) = target by monotone bisection.
    lo, hi = 0.0, 1.0
    for _ in range(100):
        p = (lo + hi) / 2
        term = math.exp(n * math.log1p(-p))
        acc = term
        for j in range(k):
            term *= ((n - j) / (j + 1)) * (p / (1 - p))
            acc += term
        if acc > target:
            lo = p
        else:
            hi = p
    return (hi + lo) / 2


@lru_cache(None)
def rates(n, k):
    return {
        "n": n,
        "leads": k,
        "lead_fraction": k / n,
        "lead_cp95": [endpoint(n, k - 1, 0.975), endpoint(n, k, 0.025)],
        "zero_upper": {
            level: {
                "poisson": -math.log(a) / n,
                "clopper_pearson": -math.expm1(math.log(a) / n),
            }
            for level, a in [("95", 0.05), ("99", 0.01)]
        },
    }


def compute(tables):
    draws, grid, deep, new, lit, rec = tables
    assert len(draws) == len(rec["draws"]) == 15
    ranges = []
    for i, (r, stamp) in enumerate(zip(draws, rec["draws"], strict=True)):
        assert r["draw"] == stamp["draw"] == (f"Sample {i}" if i else "Pilot")
        lo, hi = int(r["index_lo"]), int(r["index_hi"])
        assert (
            hi - lo + 1
            >= int(r["raw"])
            == stamp["unique_ids"]
            == (250000 if i else 4340)
        )
        assert all(hi < a or lo > b for a, b in ranges)
        ranges.append((lo, hi))
        assert r["controls_tested"] == r["controls_recovered"] == "7"
        assert (
            int(r["raw"])
            >= int(r["strict_parent"])
            >= int(r["strict_eligible"])
            >= int(r["strict_stage1"])
        )
        assert int(r["raw"]) >= int(r["eligible"]) >= int(r["strict_eligible"])
        assert int(r["eligible"]) >= int(r["stage1"]) >= int(r["strict_stage1"])
        if i:
            assert int(r["stage1"]) >= int(r["stage2"]) >= int(r["both_inside_3"])
        else:
            assert r["stage2"] == "" and r["stage1"] == "1"
        assert stamp["overlap_with_14"] == (None if i in (2, 14) else 0)
        group = [x for x in grid if int(x["sample"]) == i]
        assert len(group) == int(r["both_inside_3"])
        assert sum(not x["veto"] for x in group) == int(r["localized"])
        assert int(r["deep_fields"]) == sum(int(x["sample"]) == i for x in deep)
    assert sorted(range(15), key=ranges.__getitem__) == [0, 1, *range(3, 15), 2]
    assert rec["controls_overlap"] == rec["overlap"] == 0
    assert rec["prior_large_distinct"] == sum(
        int(draws[i]["raw"]) for i in [1, *range(3, 14)]
    )
    assert rec["ascending_large_distinct"] == rec["prior_large_distinct"] + int(
        draws[14]["raw"]
    )
    assert rec["direct_distinct"] == rec["ascending_large_distinct"] + int(
        draws[0]["raw"]
    )
    ids = {x["gaia_dr3"]: x for x in grid}
    assert len(ids) == len(grid) == len({x["random_index"] for x in grid})
    for g, x in ids.items():
        i = int(x["sample"])
        a, b = ranges[i]
        assert i > 0 and a <= int(x["random_index"]) <= b and g.isdigit() and int(g) > 0
        assert (
            float(x["ruwe"]) < 1.4
            and float(x["w1mpro"]) - float(x["w3mpro"]) >= 1 - 1e-12
        )
        assert float(x["w3snr"]) >= 5 and float(x["w4snr"]) >= 3
        assert x["veto"] in ("", "known-disk", "Gaia-companion")
        for band in ("w3", "w4"):
            dx, dy = [float(x[band + "_" + k]) for k in ("dx", "dy")]
            assert (
                (4 * dx).is_integer()
                and (4 * dy).is_integer()
                and math.hypot(dx, dy) < 3
            )
    survivors = {x["gaia_dr3"]: x for x in deep + new}
    assert len(survivors) == len(deep) + len(new)
    assert set(survivors) == {g for g, x in ids.items() if not x["veto"]}
    for g, r in survivors.items():
        x = ids[g]
        assert (
            r["sample"] == x["sample"]
            and abs(1000 / float(r["pc"]) - float(x["parallax"])) < 0.000006
        )
        assert (
            0 <= float(r["ra_deg"]) < 360
            and abs(float(r["dec_deg"])) <= 90
            and abs(float(r["b_deg"])) <= 90
        )
        for b in ["w3", "w4"]:
            assert float(r[b + "snr"]) == float(x[b + "snr"])
            assert (
                abs(
                    math.hypot(float(x[b + "_dx"]), float(x[b + "_dy"]))
                    - float(r[b + "_offset"])
                )
                < 1e-12
            )
    for r in new:
        assert (
            r["sample"] == "14"
            and r["cautions"]
            and float(r["w1_w3"]) >= 1
            and int(r["visits"]) >= 10
            and float(r["baseline_yr"]) >= 8
        )
    for r in deep:
        assert 1 <= int(r["sample"]) <= 13 and int(r["score"]) == score(r)
        assert r["rubric"] == ("rescore" if int(r["sample"]) < 4 else "uniform")
        assert (
            r["confirmed"] == "0"
            and r["evidence"]
            and bool(r["priority"]) == (r["disposition"] == "lead")
        )
    leads = sorted((r for r in deep if r["priority"]), key=lambda r: r["priority"])
    assert [r["priority"] for r in leads] == ["1", "2"]
    for s, r in zip(rec["leaders"], leads, strict=True):
        assert (
            r["gaia_dr3"] == s["gaia_dr3"] and strict(s) and strict(ids[s["gaia_dr3"]])
        )
        assert s["random_index"] == ids[s["gaia_dr3"]]["random_index"]
        for info in s["injections"].values():
            arr = sorted(
                info["trial_radii"], key=lambda y: math.inf if y is None else y
            )
            assert (
                len(arr) == info["n"] == 138
                and arr.count(None) == info["failed"] + info["bound"]
            )
            assert [
                arr[math.ceil(q * len(arr)) - 1] for q in (0.5, 0.9, 0.95, 0.99)
            ] == info["radii"]
    assert rec["spectroscopy"]["gaia"] == leads[0]["gaia_dr3"]
    controls = []
    prior = set()
    for r in lit:
        g = r["gaia_dr3"]
        if r["kind"] == "benchmark":
            assert (
                r["sample"] == "control"
                and float(r["w1_w3"]) >= 1
                and float(r["w3snr"]) >= 5
                and float(r["w4snr"]) >= 3
            )
            controls.append(g)
        else:
            assert all(r[k] == survivors[g][k] for k in ("sample", "w3snr", "w4snr"))
            if r["kind"] in ("disk", "excess", "rejection"):
                prior.add(g)
    assert (
        controls == rec["control_ids"]
        and len(set(controls)) == 7
        and not ids.keys() & set(controls)
    )
    assert prior == {x["gaia_dr3"] for x in deep if x["disposition"] == "prior"}

    def totals(n):
        return {k: sum(int(x[k] or 0) for x in draws[:n]) for k in list(draws[0])[3:13]}

    audit = totals(14)
    all_draws = totals(15)
    assert all_draws["raw"] == rec["direct_distinct"] + int(draws[2]["raw"])
    comp = rec["comparison"]
    ratio = comp["observed_mJy"] / comp["photosphere_mJy"]
    assert comp["gaia_dr3"] in prior and len(comp["other_w3_ratios"]) == 372
    rank = 1 + sum(x > ratio for x in comp["other_w3_ratios"])
    return dict(
        mizuki_w3_rank=rank,
        mizuki_w3_ratio=ratio,
        audited=audit,
        screened=all_draws,
        direct_union=rec["direct_distinct"],
        confirmed=sum(int(x["confirmed"]) for x in deep),
        lead_ids=[x["gaia_dr3"] for x in leads],
        limits={
            k: rates(audit[k], len(leads))
            for k in ("raw", "eligible", "strict_eligible")
        },
        dispositions=dict(Counter(x["disposition"] for x in deep)),
        vetoes=dict(Counter(r["veto"] for r in grid if r["veto"])),
        strict_deep_fields=sum(strict(ids[r["gaia_dr3"]]) for r in deep),
        perfect=sum(r["score"] == "10" for r in deep),
        within_ten_deg=sum(abs(float(r["b_deg"])) < 10 for r in deep),
        no_w4_fit=sum(not r["w4_fit"] for r in deep),
        controls_per_draw=len(controls),
    )


if __name__ == "__main__":
    out = json.dumps(compute(load()), sort_keys=True, indent=2, allow_nan=False)
    (D / "summary_metrics.json").write_text(out + "\n")
    print(out)
