"""Build four print figures from the released census and field tables."""

import csv, os, tempfile, json
from pathlib import Path

cache = tempfile.TemporaryDirectory()
os.environ.update(MPLCONFIGDIR=cache.name, MPLBACKEND="Agg")
import matplotlib.pyplot as plt
import numpy as np

ink, teal, orange, gray, pale = "#112F45", "#00776F", "#B24B19", "#496377", "#DCE7EB"
plt.rcParams.update(
    {
        "font.size": 11,
        "text.color": ink,
        "axes.labelcolor": ink,
        "xtick.color": gray,
        "ytick.color": ink,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.spines.left": False,
        "axes.spines.bottom": False,
        "axes.titleweight": "bold",
        "axes.titlecolor": ink,
        "axes.titlepad": 11,
        "axes.axisbelow": True,
        "grid.color": pale,
        "xtick.major.size": 0,
        "ytick.major.size": 0,
    }
)
d = Path("data")
s = json.loads((d / "summary_metrics.json").read_text())


def read(name):
    with (d / (name + ".csv")).open() as f:
        return list(csv.DictReader(f))


deep = read("forensic_survivors_s1_s13")
new = read("sample14_stage2_survivors")


def export(f, n):
    f.savefig(
        n + ".png", dpi=240, metadata={"Software": "Matplotlib"}, facecolor="white"
    )
    plt.close(f)


fig, ax = plt.subplots(figsize=(9, 3.65))
fig.subplots_adjust(left=0.19, bottom=0.18, right=0.98, top=0.93)
cols = ["raw", "eligible", "stage1", "stage2", "both_inside_3", "localized"]
yy = np.arange(len(cols))
for k, c, shift in [("audited", teal, 0.178), ("screened", ink, -0.178)]:
    values = [s[k][q] for q in cols]
    ax.hlines(yy + shift, 0, np.log10(values), lw=4, color=c)
    ax.scatter(np.log10(values), yy + shift, s=32, color=c)
    for y, v in zip(yy, values):
        ax.text(
            np.log10(v) + 0.14,
            y + shift,
            f"{v:,}",
            va="center",
            size=10,
            color=c,
            weight="bold",
        )
ax.set(
    yticks=yy,
    yticklabels=["Drawn", "Eligible", "Stage 1", "Stage 2", "Inside 3″", "Localized"],
    ylim=(5.55, -0.55),
    xlim=(0, 7.82),
    xticks=range(7),
    xticklabels=["1", "10", "100", "1k", "10k", "100k", "1M"],
)
ax.grid(axis="x")
ax.text(7.8, 2.96, "Through Sample 14", color=ink, ha="right", weight="bold", size=10)
ax.text(7.8, 3.55, "Through Sample 13", color=teal, ha="right", weight="bold", size=10)
ax.set_xlabel("Sources   /   logarithmic scale", labelpad=6)
export(fig, "fig1-census-funnel")

fig, (a, b) = plt.subplots(
    1, 2, figsize=(9, 3.92), gridspec_kw={"width_ratios": [1, 1.18]}
)
fig.subplots_adjust(left=0.20, right=0.98, bottom=0.16, top=0.86, wspace=0.27)
keys = ["diffuse", "optical", "close", "unstable", "prior", "radio", "lead"]
vals = [s["dispositions"][k] for k in keys]
colors = [gray] * 4 + [orange, gray, teal]
a.barh(range(7), vals, color=colors, height=0.63)
a.set(
    yticks=range(7),
    yticklabels=[
        "Diffuse sky",
        "Optical blend",
        "Close Gaia pair",
        "Unstable fit",
        "Prior report",
        "Radio neighbor",
        "Follow-up",
    ],
    ylim=(6.6, -0.6),
    xlim=(0, 27),
    xticks=[0, 10, 20],
    xlabel="Fields",
)
a.grid(axis="x")
a.set_title("Primary disposition", loc="left")
for y, v in enumerate(vals):
    a.text(v + 0.65, y, str(v), va="center", weight="bold", color=colors[y])
b.set_title("Image score by field", loc="left")
for i in range(11):
    group = [r for r in deep if int(r["score"]) == i]
    group.sort(key=lambda r: keys.index(r["disposition"]))
    for j, r in enumerate(group):
        b.scatter(i, j + 1, s=60, color=colors[keys.index(r["disposition"])])
b.set(
    xticks=range(11),
    yticks=[],
    xlim=(-0.6, 10.6),
    ylim=(0.35, 12),
    xlabel="Points out of 10",
)
b.grid(axis="x")
export(fig, "fig2-forensic-outcomes")

fig, (a, b) = plt.subplots(1, 2, figsize=(9, 4.15))
fig.subplots_adjust(left=0.092, right=0.98, bottom=0.24, top=0.87, wspace=0.29)
for ax in (a, b):
    ax.grid()
a.axhspan(-10, 10, color="#EFF4F6", zorder=-2)
a.set(
    xlim=(0, 310),
    ylim=(-65, 65),
    yticks=[-60, -30, 0, 30, 60],
    xlabel="Inverse-parallax distance (pc)",
    ylabel="Galactic latitude (deg)",
)
a.set_title("Position relative to the plane", loc="left", size=12)
b.set(
    xlim=(0, 6.55),
    ylim=(0, 7.65),
    xlabel="Fitted W3 radius (arcsec)",
    ylabel="Fitted W4 radius (arcsec)",
)
b.set_title("Neighbor model", loc="left", size=12)
for j in [2, 3]:
    b.axvline(j, color=gray, ls="--" if j == 2 else ":", lw=1)
    b.axhline(j, color=gray, ls="--" if j == 2 else ":", lw=1)
for group, name, c, m, sz in [
    (
        [r for r in deep if r["disposition"] not in ("lead", "prior")],
        "Other audited",
        gray,
        "o",
        34,
    ),
    (new, "Screen only", ink, "x", 45),
    ([r for r in deep if r["disposition"] == "prior"], "Prior report", orange, "s", 55),
    ([r for r in deep if r["priority"]], "Follow-up", teal, "D", 85),
]:
    for ax, x, y in [(a, "pc", "b_deg"), (b, "w3_fit", "w4_fit")]:
        g = [r for r in group if r.get(y)]
        if not g:
            continue
        ax.scatter(
            [float(r[x]) for r in g],
            [float(r[y]) for r in g],
            marker=m,
            s=sz,
            color=c,
            linewidths=1.6 if m == "x" else 0.55,
            edgecolors=None if m == "x" else "white",
            label=name,
        )
fig.legend(
    *a.get_legend_handles_labels(),
    loc="lower center",
    ncol=4,
    frameon=False,
    handletextpad=0.35,
    columnspacing=1.8,
)
export(fig, "fig3-sky-parameter-space")

fig, (a, b) = plt.subplots(1, 2, figsize=(9, 3.36))
fig.subplots_adjust(left=0.17, right=0.975, top=0.80, bottom=0.25, wspace=0.17)
for ax, title in [(a, "No confirmations"), (b, "Two follow-up leads")]:
    ax.set_title(title, loc="left", size=12)
    ax.grid(axis="x")
    ax.set(
        ylim=(2.5, -0.5),
        yticks=[0, 1, 2],
        yticklabels=["Raw", "Eligible", "Strict eligible"] if ax is a else [],
        xlabel="Per million sources",
    )
a.set(xlim=(0, 6.2), xticks=[0, 2, 4, 6])
b.set(xlim=(0, 9.4), xticks=[0, 3, 6, 9])
for i, k in enumerate(["raw", "eligible", "strict_eligible"]):
    v = s["limits"][k]
    for level, c, off in [("99", orange, 0.13), ("95", ink, -0.13)]:
        q = 1e6 * v["zero_upper"][level]["clopper_pearson"]
        a.hlines(i + off, 0, q, lw=2.8, color=c)
        a.scatter(
            q,
            i + off,
            marker=">",
            s=60,
            color=c,
            label=level + "% upper" if not i else None,
        )
    lo, hi = np.array(v["lead_cp95"]) * 1e6
    b.hlines(i, lo, hi, lw=2.5, color=teal)
    b.vlines([lo, hi], i - 0.1, i + 0.1, lw=2, color=teal)
    b.scatter(
        v["lead_fraction"] * 1e6,
        i,
        color=teal,
        s=65,
        label="95% interval" if not i else None,
    )
fig.legend(
    loc="lower center",
    frameon=False,
    ncol=3,
    fontsize=10,
    handletextpad=0.3,
    bbox_to_anchor=(0.54, -0.02),
)
export(fig, "fig4-upper-limits")
