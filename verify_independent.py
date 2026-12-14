"""Independent relational checks, direct probability tails and PDF geometry."""

import csv, json, subprocess, hashlib, math, copy, re
from collections import Counter
from pathlib import Path
from decimal import Decimal as D, getcontext
from xml.etree import ElementTree as ET

if not __debug__:
    raise SystemExit("Assertions required")
getcontext().prec = 44


def files():
    entries = []
    for p in Path(".").rglob("*"):
        if p.parts[0] == ".git":
            continue
        assert not p.is_symlink()
        if p.is_file() and str(p) != "SHA256SUMS.txt":
            with p.open("rb") as f:
                digest = hashlib.file_digest(f, "sha256").hexdigest()
            entries.append(digest + "  " + str(p))
    assert len(entries) == 22 and sorted(entries) == sorted(
        Path("SHA256SUMS.txt").read_text().splitlines()
    )


def paper():
    path = "Manuscript.pdf"
    content = Path(path).read_bytes()
    assert content.startswith(b"%PDF-") and content.rstrip().endswith(b"%%EOF")
    tree = ET.fromstring(subprocess.check_output(["pdftotext", "-bbox", path, "-"]))
    pages = tree.findall(".//{*}page")
    assert len(pages) == 13
    for page in pages:
        assert float(page.get("width")) == 612 and float(page.get("height")) == 792
        for word in page.findall(".//{*}word"):
            assert 36 < float(word.get("xMin")) < float(word.get("xMax")) < 577, (
                word.text
            )
            assert 14 < float(word.get("yMin")) < float(word.get("yMax")) < 780, (
                word.text
            )
    md = Path("Manuscript.md").read_text()
    links = set(re.findall(r"https://[^)\s]+", md))
    assert len(links) == 43
    for link in links:
        assert link.encode() in content
    text = subprocess.check_output(["pdftotext", path, "-"], text=True)
    assert "*" not in text and text.count("\f") == 13
    for token in (
        "3,254,340",
        "3,504,340",
        "1,218,050",
        "829,821",
        "4404112795931977984",
        "3061588035898344064",
        "133847437396606720",
        "unconfirmed",
        "technosignatures",
    ):
        assert token in text and token in md
    return text


def read():
    inp = {}
    for path in Path("data").iterdir():
        if path.suffix == ".json":
            inp[path.stem] = json.loads(path.read_text(), parse_float=D)
        else:
            with path.open() as f:
                labels, *body = csv.reader(f)
            assert len(labels) == len(set(labels))
            inp[path.stem] = [dict(zip(labels, row, strict=True)) for row in body]
    return inp


def close(x, y, eps="1e-14"):
    assert abs(x - y) < D(eps), (x, y)


def tails(n, t):
    assert n == t["n"] and t["leads"] == 2
    close(t["lead_fraction"], D(2) / n, "1e-19")
    for cl in ["95", "99"]:
        q = t["zero_upper"][cl]
        goal = (100 - D(cl)) / 100
        close((-q["poisson"] * n).exp(), goal)
        close((1 - q["clopper_pearson"]) ** n, goal)
    # The lower endpoint gives 2.5% above 1. The upper gives 2.5% below 3.
    lo, hi = t["lead_cp95"]
    assert 0 < lo < t["lead_fraction"] < hi < 1
    close((1 - lo) ** (n - 1) * (1 + (n - 1) * lo), D(".975"))
    close(
        sum(math.comb(n, i) * hi**i * (1 - hi) ** (n - i) for i in range(3)), D(".025")
    )


def audit(d, txt):
    c = d["census_15_draws"]
    s = d["summary_metrics"]
    proof = d["receipts"]
    g = d["inside_three_arcsec"]
    f = d["forensic_survivors_s1_s13"]
    last = d["sample14_stage2_survivors"]
    sources = d["benchmarks_and_rediscoveries"]
    assert len(c) == 15 and len(g) == 82 and len(f) == 63 and len(last) == 7
    assert [r["draw"] for r in c] == ["Pilot"] + [f"Sample {i}" for i in range(1, 15)]
    bounds = sorted(
        (int(r["index_lo"]), int(r["index_hi"]), i) for i, r in enumerate(c)
    )
    assert [v[2] for v in bounds] == [0, 1] + list(range(3, 15)) + [2]
    assert bounds[-2:] == [(621589842, 673227323, 14), (1760201809, 1811709498, 2)]
    prev = -1
    for lo, hi, i in bounds:
        assert prev < lo <= hi and hi - lo >= int(c[i]["raw"]) - 1
        prev = hi
        assert f"{lo:,}–{hi:,}" in txt
        a = proof["draws"][i]
        assert a["draw"] == c[i]["draw"] and a["unique_ids"] == int(c[i]["raw"]) == (
            4340 if not i else 250000
        )
        assert a["overlap_with_14"] == (None if i in (2, 14) else 0)
        assert re.fullmatch("[0-9a-f]{64}", a["id_digest_sha256"])
        assert (
            int(c[i]["controls_recovered"])
            == int(c[i]["controls_tested"])
            == s["controls_per_draw"]
            == 7
        )
        raw, parent, elig, se, h, sh, v, b, loc, aud = [
            int(c[i][k] or 0)
            for k in "raw strict_parent eligible strict_eligible stage1 strict_stage1 stage2 both_inside_3 localized deep_fields".split()
        ]
        assert (
            raw >= parent >= se >= sh
            and raw >= elig >= se
            and elig >= h >= sh
            and h >= v >= b >= loc >= aud
        )
        if not i:
            assert c[i]["stage2"] == "" and h == 1
        if i in [0, 2]:
            assert se == elig and sh == h
        assert b == sum(x["sample"] == str(i) for x in g)
        assert loc == sum(x["sample"] == str(i) and not x["veto"] for x in g)
        assert aud == sum(x["sample"] == str(i) for x in f) == (loc if i < 14 else 0)
    assert proof["overlap"] == proof["controls_overlap"] == 0
    assert (
        proof["prior_large_distinct"] == 3000000
        and proof["ascending_large_distinct"] == 3250000
    )
    direct = sum(int(x["raw"]) for i, x in enumerate(c) if i != 2)
    assert s["direct_union"] == proof["direct_distinct"] == direct == 3254340
    assert direct + int(c[2]["raw"]) == 3504340
    for name, draws in [("audited", c[:-1]), ("screened", c)]:
        summary = s[name]
        assert len(summary) == 10
        for col in summary:
            assert summary[col] == sum(int(x[col]) for x in draws if x[col])
    assert set(s["limits"]) == {"raw", "eligible", "strict_eligible"}
    for key, t in s["limits"].items():
        tails(s["audited"][key], t)
        for value in [
            t["lead_fraction"],
            *t["lead_cp95"],
            *[u for z in t["zero_upper"].values() for u in z.values()],
        ]:
            assert f"{value * 1000000:.6f}" in txt
    catalog = {x["gaia_dr3"]: x for x in f + last}
    assert len(catalog) == 70 and len(set(x["gaia_dr3"] for x in g)) == 82
    assert len(set(x["random_index"] for x in g)) == 82
    assert len(set(x["allwise"] for x in catalog.values())) == 70
    strict = set()
    for r in g:
        sid = r["gaia_dr3"]
        z = c[int(r["sample"])]
        assert int(z["index_lo"]) <= int(r["random_index"]) <= int(z["index_hi"])
        assert D(r["w1mpro"]) - D(r["w3mpro"]) >= 1 and D(r["ruwe"]) < D("1.4")
        assert (
            D(r["w3snr"]) >= 5
            and D(r["w4snr"]) >= 3
            and D(r["parallax_over_error"]) > 5
        )
        if (
            D(r["parallax"]) > D("3.33333334")
            and D(r["parallax_over_error"]) > 10
            and 8 <= D(r["phot_g_mean_mag"]) <= 18
            and r["bp_rp"]
        ):
            strict.add(sid)
        assert bool(r["veto"]) == (sid not in catalog)
        for band in ("w3", "w4"):
            sq = sum(D(r[band + "_" + j]) ** 2 for j in ("dx", "dy"))
            assert sq < 9
            if sid in catalog:
                x = catalog[sid]
                assert x["sample"] == r["sample"] and D(x[band + "snr"]) == D(
                    r[band + "snr"]
                )
                close(sq, D(x[band + "_offset"]) ** 2, "1e-13")
                close(D(r["parallax"]), 1000 / D(x["pc"]), "0.0000051")
    assert (
        Counter(x["veto"] for x in g if x["veto"])
        == s["vetoes"]
        == {"known-disk": 5, "Gaia-companion": 7}
    )
    assert len(strict & {x["gaia_dr3"] for x in f}) == s["strict_deep_fields"] == 55
    assert all(
        x["sample"] == "14"
        and x["cautions"]
        and D(x["w1_w3"]) >= 1
        and x["gaia_dr3"] in txt
        for x in last
    )
    for x in f:
        assert x["rubric"] == ("uniform" if int(x["sample"]) >= 4 else "rescore")
        assert x["evidence"] and x["confirmed"] == "0" and 0 < float(x["pc"]) < 300
        assert (x["disposition"] == "lead") == bool(x["priority"])
        # Count failures instead of adding awarded points.
        fails = int(abs(D(x["rho90"])) >= D(".8"))
        fails += int(any(not x[k] or D(x[k]) >= 2 for k in ["w3_fit", "w4_fit"]))
        for band, low, high, cut in [("w3", 9, 13, 10), ("w4", 14, 21, 5)]:
            b = lambda k: D(x[band + "_" + k])
            assert 0 <= b("gt3") <= b("frames") and b("frames") > 0
            assert bool(x[band + "_fit"]) == (b("amplitude") > 0)
            if x[band + "_fit"]:
                close(b("fit") ** 2, b("east") ** 2 + b("north") ** 2, "1e-12")
            fails += int(D(x[band + "snr"]) < cut) + int(b("contrast") < 5)
            fails += int(b("free_r") >= 3 or b("fwhm") < low or b("fwhm") > high)
            fails += int(b("gt3") < (3 if band == "w4" else b("frames") / 2))
        assert int(x["score"]) == 10 - fails
    assert (
        s["confirmed"] == 0 and s["perfect"] == sum(x["score"] == "10" for x in f) == 5
    )
    assert s["within_ten_deg"] == sum(-10 < D(x["b_deg"]) < 10 for x in f) == 29
    assert s["no_w4_fit"] == sum(x["w4_fit"] == "" for x in f) == 3
    assert (
        Counter(x["disposition"] for x in f)
        == s["dispositions"]
        == dict(diffuse=23, optical=10, unstable=8, close=8, prior=7, radio=5, lead=2)
    )
    lead = [
        g for _, g in sorted((x["priority"], x["gaia_dr3"]) for x in f if x["priority"])
    ]
    assert (
        lead
        == s["lead_ids"]
        == [r["gaia_dr3"] for r in proof["leaders"]]
        == ["3061588035898344064", "133847437396606720"]
    )
    assert set(lead) <= strict and [catalog[g]["score"] for g in lead] == ["9", "7"]
    for obj in proof["leaders"]:
        for stats in obj["injections"].values():
            rr = stats["trial_radii"]
            valid = sorted(q for q in rr if q is not None)
            assert (
                stats["n"] == len(rr) == 138
                and len(valid) + stats["failed"] + stats["bound"] == 138
            )
            assert [
                valid[j] if j < len(valid) else None for j in (68, 124, 131, 136)
            ] == stats["radii"]
    ctrl = set()
    prior = set()
    for obj in sources:
        g = obj["gaia_dr3"]
        assert obj["reference"] and obj["evidence"]
        if obj["sample"] == "control":
            assert (
                obj["kind"] == "benchmark"
                and D(obj["w1_w3"]) >= 1
                and D(obj["w3snr"]) >= 5
                and D(obj["w4snr"]) >= 3
            )
            ctrl.add(g)
        else:
            assert g in catalog and all(
                catalog[g][key] == obj[key] for key in ("sample", "w3snr", "w4snr")
            )
            if obj["kind"] in {"excess", "disk", "rejection"}:
                prior.add(g)
    assert (
        len(ctrl) == 7
        and ctrl == set(proof["control_ids"])
        and ctrl.isdisjoint(row["gaia_dr3"] for row in d["inside_three_arcsec"])
    )
    assert prior == {x["gaia_dr3"] for x in f if x["disposition"] == "prior"}
    comp = proof["comparison"]
    ratio = comp["observed_mJy"] / comp["photosphere_mJy"]
    close(ratio, s["mizuki_w3_ratio"])
    ranked = sorted(comp["other_w3_ratios"] + [ratio], reverse=True)
    assert len(ranked) == 373 and ranked.index(ratio) + 1 == s["mizuki_w3_rank"] == 2
    assert comp["gaia_dr3"] == "4404112795931977984" and comp["gaia_dr3"] in prior
    assert catalog[comp["gaia_dr3"]]["w4snr"] == "45.1"
    assert (
        proof["spectroscopy"]["type"] == "K7"
        and proof["spectroscopy"]["gaia"] == lead[0]
    )


def mutate(d, txt):
    changes = []

    def change(table, row, **kw):
        for k, v in kw.items():
            changes.append((table, row, k, v))

    change(
        "census_15_draws",
        2,
        index_lo="673227323",
        raw="249999",
        strict_eligible="63000",
        stage1="112",
        stage2="44",
        controls_tested="6",
    )
    change(
        "census_15_draws",
        14,
        index_hi="673227322",
        deep_fields="1",
        localized="6",
        both_inside_3="7",
        controls_recovered="8",
    )
    change(
        "inside_three_arcsec",
        0,
        w1mpro="10",
        ruwe="2",
        random_index="1",
        w4_dx="4",
        w3snr="12",
        parallax="4",
        veto="Gaia-companion",
    )
    change(
        "forensic_survivors_s1_s13",
        0,
        score="6",
        sample="2",
        priority="1",
        confirmed="1",
        w3_fit="1.5",
        w4_frames="0",
        w4_gt3="4",
        w3_contrast="1",
        w4_fwhm="25",
        rho90="0.99",
        w4_amplitude="0",
        disposition="diffuse",
        evidence="",
        rubric="uniform",
    )
    change(
        "sample14_stage2_survivors",
        2,
        sample="1",
        w1_w3="0.8",
        w3_offset="1",
        w4snr="5.5",
        cautions="",
    )
    change("benchmarks_and_rediscoveries", 1, kind="excess", w4snr="1.4", w1_w3="0.2")
    change("receipts", "comparison", photosphere_mJy=D("4.1"))
    change("receipts", "spectroscopy", type="M2")
    change("summary_metrics", "screened", eligible=123, raw=3504339)
    change("summary_metrics", "audited", strict_parent=1450000, stage1=1704)
    for k in ("raw", "eligible", "strict_eligible"):
        for name in ("lead_cp95", "poisson", "clopper_pearson"):
            changes.append(("probability", k, name, D(".001")))
    for table, row, key, value in changes:
        alt = copy.deepcopy(d)
        if table == "probability":
            limit = alt["summary_metrics"]["limits"][row]
            if key == "lead_cp95":
                limit[key][0] = value
            else:
                limit["zero_upper"]["99"][key] = value
        else:
            assert alt[table][row][key] != value
            alt[table][row][key] = value
        try:
            audit(alt, txt)
        except AssertionError:
            continue
        raise RuntimeError(f"Accepted change in {table} {row} {key}")
    return len(changes)


if __name__ == "__main__":
    files()
    d = read()
    txt = paper()
    audit(d, txt)
    n = mutate(d, txt)
    print(
        f"Independent PASS | 105 interval pairs implied by ordering | 552 injection outcomes | 18 tail tests | {n}/{n} mutations rejected"
    )
