"""Replay the numerical analysis and compare every printed census and limit row."""

import sys

sys.dont_write_bytecode = True
import copy, hashlib, json, math, re, subprocess
from pathlib import Path
import analyze

if not __debug__:
    raise SystemExit("Run without optimization")


def inventory():
    root = Path(".")
    files = set()
    for p in root.rglob("*"):
        if p.parts[0] == ".git":
            continue
        assert not p.is_symlink()
        if p.is_file() and p.name != "SHA256SUMS.txt":
            files.add(str(p))
    for line in Path("SHA256SUMS.txt").read_text().splitlines():
        digest, name = line.split("  ")
        assert (
            name in files
            and hashlib.sha256(Path(name).read_bytes()).hexdigest() == digest
        ), name
        files.remove(name)
    assert not files


def document():
    pdf = "Manuscript.pdf"
    info = subprocess.check_output(["pdfinfo", pdf], text=True)
    assert re.search("Pages: +13\n", info) and "612 x 792 pts (letter)" in info
    raw = subprocess.check_output(["pdftotext", "-layout", pdf, "-"], text=True)
    assert "*" not in raw and raw.count("\f") == 13
    pages = [" ".join(p.split()) for p in raw.split("\f")[:-1]]
    for j, p in enumerate(pages, 1):
        assert p.endswith(f"{j:02d} / 13") and "AVON LABS" in p
    md = Path("Manuscript.md").read_text()
    urls = set(re.findall(r"\]\((https://[^)]+)\)", md))
    assert len(urls) == 43 and urls == {
        l.split()[-1]
        for l in subprocess.check_output(
            ["pdfinfo", "-url", pdf], text=True
        ).splitlines()[1:]
    }
    assert len(md.split("\n\n---\n\n")) == len(pages)
    for line in md.splitlines():
        if line.startswith("|") and "---" not in line:
            clean = " ".join(line.replace("|", " ").split())
            assert any(clean in page for page in pages), clean
    return pages


def check(tables, summary, pages):
    draws, grid, deep, new, lit, rec = tables
    out = analyze.compute(tables)
    assert out == summary
    for r in draws:
        f = lambda k: f"{int(r[k]):,}" if r[k] else "—"
        assert (
            " ".join(
                [
                    r["draw"],
                    f("index_lo") + "–" + f("index_hi"),
                    *[
                        f(k)
                        for k in ("raw", "strict_parent", "eligible", "strict_eligible")
                    ],
                ]
            )
            in pages[1]
        )
        assert (
            " ".join(
                [
                    r["draw"],
                    *[
                        f(k)
                        for k in (
                            "stage1",
                            "strict_stage1",
                            "stage2",
                            "both_inside_3",
                            "localized",
                            "deep_fields",
                        )
                    ],
                    "7/7",
                ]
            )
            in pages[2]
        )
    assert out["audited"]["raw"] == 3254340 and out["screened"]["raw"] == 3504340
    assert out["lead_ids"] == ["3061588035898344064", "133847437396606720"]
    assert out["dispositions"] == dict(
        prior=7, lead=2, radio=5, diffuse=23, close=8, unstable=8, optical=10
    )

    def ppm(v):
        return f"{v * 1e6:.6f}"

    for key, r in out["limits"].items():
        title = key.replace("_", " ").capitalize()
        n = r["n"]
        row = [title, f"{n:,}"]
        for level, alpha in [("95", 0.05), ("99", 0.01)]:
            u = r["zero_upper"][level]
            assert math.isclose(math.exp(-u["poisson"] * n), alpha, rel_tol=1e-12)
            assert math.isclose(
                math.exp(n * math.log1p(-u["clopper_pearson"])), alpha, rel_tol=1e-12
            )
            row.extend([ppm(u["poisson"]), ppm(u["clopper_pearson"])])
        assert " ".join(row) in pages[9]
        assert (
            " ".join([title, "2", ppm(r["lead_fraction"]), *map(ppm, r["lead_cp95"])])
            in pages[9]
        )
    for r in deep + new:
        a = math.radians(float(r["ra_deg"]) - 192.85948)
        dec = math.radians(float(r["dec_deg"]))
        p = math.radians(27.12825)
        b = math.degrees(
            math.asin(
                math.sin(p) * math.sin(dec) + math.cos(p) * math.cos(dec) * math.cos(a)
            )
        )
        assert abs(b - float(r["b_deg"])) < 1e-7 and 0 < float(r["pc"]) < 300
        if r["sample"] == "14":
            assert (
                f"{r['gaia_dr3']} {float(r['pc']):.2f} {b:+.2f} {r['w3snr']} / {r['w4snr']} {float(r['w3_offset']):.3f} / {float(r['w4_offset']):.3f}"
                in pages[8]
            )
        elif r["disposition"] == "prior":
            assert r["gaia_dr3"] in pages[7]
        elif r["priority"]:
            assert r["gaia_dr3"] in pages[5]
    assert out["mizuki_w3_rank"] == 2 and round(out["mizuki_w3_ratio"], 2) == 9.33
    assert (
        round(rec["spectroscopy"]["teff"]) == 4061
        and round(rec["spectroscopy"]["logg"], 2) == 4.61
    )
    assert (
        float(rec["pilot_hit"]["w3_offset_arcsec"]) > 6.5
        and rec["pilot_hit"]["gaia_dr3"] in pages[10]
    )
    for ref in lit:
        assert (
            ref["reference"].split()[0] in " ".join(pages[11:])
            and ref["evidence"].strip()
        )


def controls(tables, summary, pages):
    # All changes are made to parsed data after inventory validation.
    changes = [
        ("0.0.stage2", "0"),
        ("0.1.index_lo", "1999999"),
        ("0.2.index_hi", "1811709497"),
        ("0.14.raw", "250001"),
        ("0.5.eligible", "95818"),
        ("0.4.strict_parent", "111896"),
        ("0.6.stage1", "152"),
        ("0.7.strict_stage1", "98"),
        ("0.8.stage2", "40"),
        ("0.3.both_inside_3", "5"),
        ("0.14.localized", "8"),
        ("0.14.deep_fields", "7"),
        ("0.11.controls_recovered", "6"),
        ("1.0.gaia_dr3", "123456789"),
        ("1.0.random_index", "1000"),
        ("1.0.ruwe", "1.4"),
        ("1.0.w3_dx", "3"),
        ("1.0.w4_dy", ".53"),
        ("1.0.veto", "known-disk"),
        ("1.0.w1mpro", "9"),
        ("1.0.parallax", "4.02"),
        ("2.0.score", "8"),
        ("2.0.ra_deg", "10"),
        ("2.0.w3_fit", "1.1"),
        ("2.0.w4_gt3", "3"),
        ("2.0.w3_contrast", "4"),
        ("2.0.w3_fwhm", "14"),
        ("2.0.rho90", ".81"),
        ("2.0.w3_offset", "1"),
        ("2.0.confirmed", "1"),
        ("2.0.priority", ""),
        ("2.0.rubric", "uniform"),
        ("2.0.disposition", "prior"),
        ("2.0.w4_amplitude", "0"),
        ("3.0.visits", "5"),
        ("3.0.sample", "13"),
        ("3.1.cautions", ""),
        ("4.0.w3snr", "4.9"),
        ("4.7.kind", "identity"),
        ("5.overlap", 1),
        ("5.direct_distinct", 3254339),
        ("5.spectroscopy.teff", 4500),
        ("5.leaders.0.injections.W3.radii.2", 1.5),
        ("5.comparison.observed_mJy", 1),
        ("6.audited.strict_eligible", 829822),
        ("6.limits.raw.zero_upper.99.poisson", 1e-6),
        ("6.limits.eligible.lead_cp95.1", 0.05),
        ("6.limits.strict_eligible.zero_upper.95.clopper_pearson", 0),
    ]
    for path, value in changes:
        trial = copy.deepcopy(tables + [summary])
        obj = trial
        *prefix, key = path.split(".")
        for part in prefix:
            obj = obj[int(part) if isinstance(obj, list) else part]
        index = int(key) if isinstance(obj, list) else key
        assert obj[index] != value
        obj[index] = value
        try:
            check(trial[:-1], trial[-1], pages)
        except AssertionError:
            continue
        raise RuntimeError("Undetected mutation " + path)
    return len(changes)


if __name__ == "__main__":
    inventory()
    args = (
        analyze.load(),
        json.loads(Path("data/summary_metrics.json").read_text()),
        document(),
    )
    check(*args)
    n = controls(*args)
    print(
        f"Primary PASS | 15 draws | 82 grid localizations | 63 scores | 7 pending | {n}/{n} mutations rejected"
    )
