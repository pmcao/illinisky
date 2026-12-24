import json
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
from matplotlib.patches import Rectangle
from matplotlib.ticker import FixedLocator, FixedFormatter, NullFormatter
from PIL import Image
import io
import fitz  # PyMuPDF

import argparse
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
parser = argparse.ArgumentParser(description="Reproduce Figure 1 top panel (PR #540 LMC case study).")
parser.add_argument("--data-json", type=Path, default=REPO_ROOT / "data" / "pr540_plot_series.json")
parser.add_argument("--fig4-pdf", type=Path, default=REPO_ROOT / "paper" / "figures" / "fig4_lmc_case_study.pdf")
parser.add_argument("--out-dir", type=Path, default=REPO_ROOT / "build" / "figures")
ARGS = parser.parse_args()
ARGS.out_dir.mkdir(parents=True, exist_ok=True)

DATA_JSON = str(ARGS.data_json)
FIG4_PDF = str(ARGS.fig4_pdf)
OUT_PDF = str(ARGS.out_dir / "fig1_lmc_combined_top.pdf")
OUT_PNG = str(ARGS.out_dir / "fig1_lmc_combined_top.png")

# Extract exact real Roman F146 cutout rasters from existing fig4_lmc_case_study.pdf
doc = fitz.open(FIG4_PDF)
imgs = doc[0].get_images(full=True)
cutouts = []
for img in imgs:
    base = doc.extract_image(img[0])
    if base["width"] == base["height"] or abs(base["width"] - base["height"]) <= 2:
        cutouts.append(Image.open(io.BytesIO(base["image"])).convert("RGB"))
assert len(cutouts) == 2, f"Expected 2 square Roman cutout rasters, got {len(cutouts)}"
mean_img, amp_img = cutouts[0], cutouts[1]

# Load real SkyDex PR #540 period-magnitude scatter data
series = json.load(open(DATA_JSON))

style_map = {
    "delta Scuti-like": dict(label=r"$\delta$ Scuti-like (1,100/10,990)", color="#257de0", size=5.5, alpha=0.80, z=2, edge="none", lw=0),
    "rotation or ellipsoidal-like": dict(label="Rot. / ellipsoidal (300/1,362)", color="#e69f00", size=6.0, alpha=0.82, z=3, edge="none", lw=0),
    "unclassified": dict(label="Unclassified (350/2,087)", color="#df659c", size=5.8, alpha=0.80, z=4, edge="none", lw=0),
    "contact binary-like": dict(label="Contact binary (350/1,763)", color="#ee6723", size=6.5, alpha=0.84, z=5, edge="none", lw=0),
    "detached eclipsing-like": dict(label="Detached eclipsing (200/771)", color="#00a682", size=8.5, alpha=0.92, z=6, edge="white", lw=0.35),
    "already in a catalogue": dict(label="In catalogue (490/490)", color="#8c9bab", size=5.8, alpha=0.72, z=1.5, edge="none", lw=0),
    "RR Lyrae-like": dict(label="RR Lyrae-like (5/5)", color="#008a17", size=24, alpha=1.0, z=8, edge="white", lw=0.65),
    "the four stars in the cutouts": dict(label="Cutout stars (4)", color="#1f2328", size=28, alpha=1.0, z=9, edge="white", lw=0.70),
}

def match_style(lbl):
    for k, v in style_map.items():
        if k in lbl:
            return v
    raise KeyError(lbl)

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["DejaVu Sans", "Liberation Sans", "Helvetica", "Arial"],
    "font.size": 6.6,
    "axes.titlesize": 7.2,
    "axes.titleweight": "bold",
    "axes.labelsize": 6.8,
    "xtick.labelsize": 6.2,
    "ytick.labelsize": 6.2,
    "legend.fontsize": 5.55,
    "axes.linewidth": 0.65,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})

fig = plt.figure(figsize=(7.2, 2.74), facecolor="white")
outer = gridspec.GridSpec(1, 2, figure=fig, width_ratios=[1.46, 0.96], wspace=0.34,
                          left=0.064, right=0.985, bottom=0.130, top=0.755)

# --- Panel (a): Period-Magnitude Scatter Plot (exact PR #540 data) ---
ax_sc = fig.add_subplot(outer[0])
ax_sc.set_facecolor("#FAFBFD")

plot_order = [
    "already in a catalogue",
    "delta Scuti-like",
    "rotation or ellipsoidal-like",
    "unclassified",
    "contact binary-like",
    "detached eclipsing-like",
    "RR Lyrae-like",
    "the four stars in the cutouts",
]
by_key = {}
for s in series:
    for k in plot_order:
        if k in s["label"]:
            by_key[k] = s
            break

for k in plot_order:
    s = by_key[k]
    st = match_style(s["label"])
    pts = np.asarray(s["points"], dtype=float)
    ax_sc.scatter(
        pts[:, 0], pts[:, 1],
        s=st["size"], c=st["color"], alpha=st["alpha"],
        edgecolors=st["edge"], linewidths=st["lw"],
        zorder=st["z"], rasterized=False
    )

ax_sc.set_xscale("log")
ax_sc.set_xlim(0.066, 25.0)
ax_sc.set_ylim(24.15, 17.55)  # inverted magnitude axis

ax_sc.xaxis.set_major_locator(FixedLocator([0.07, 0.1, 1, 10, 23.3]))
ax_sc.xaxis.set_major_formatter(FixedFormatter(["0.07", "0.1", "1", "10", "23.3"]))
ax_sc.xaxis.set_minor_locator(FixedLocator([0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9,2,3,4,5,6,7,8,9,20]))
ax_sc.xaxis.set_minor_formatter(NullFormatter())
ax_sc.set_yticks([18, 19, 20, 21, 22, 23, 24])

ax_sc.grid(True, which="major", color="#DFE4EC", linewidth=0.45, zorder=0)
ax_sc.grid(True, which="minor", axis="x", color="#ECEFF4", linewidth=0.30, zorder=0)
for sp in ax_sc.spines.values():
    sp.set_color("#3A414A")
ax_sc.tick_params(direction="in", which="both", top=True, right=True, length=2.4, width=0.55)
ax_sc.tick_params(which="minor", length=1.3, width=0.4)

ax_sc.set_xlabel("Period (h; orbital period for eclipsing classes)", labelpad=2.5)
ax_sc.set_ylabel("F146 magnitude (AB)", labelpad=2.0)

leg_order = [
    "delta Scuti-like", "contact binary-like",
    "detached eclipsing-like", "rotation or ellipsoidal-like",
    "unclassified", "RR Lyrae-like",
    "already in a catalogue", "the four stars in the cutouts",
]
legend_handles = []
legend_labels = []
for k in leg_order:
    st = style_map[k]
    mk = 4.9 if k in ("RR Lyrae-like", "the four stars in the cutouts") else 3.7
    h = plt.Line2D([0], [0], marker="o", linestyle="", color=st["color"],
                   markeredgecolor=("white" if st["edge"] == "white" else "none"),
                   markeredgewidth=(0.45 if st["edge"] == "white" else 0),
                   markersize=mk, label=st["label"])
    legend_handles.append(h)
    legend_labels.append(st["label"])

ax_sc.legend(
    legend_handles, legend_labels,
    loc="lower center", bbox_to_anchor=(0.48, 1.015),
    ncol=2, frameon=False, handletextpad=0.28, columnspacing=0.90, labelspacing=0.22,
    borderpad=0.0, borderaxespad=0.15
)
ax_sc.text(0.5, 1.255, "(a) LMC Variable Period\u2013Magnitude (PR #540, n = 16,978)",
           transform=ax_sc.transAxes, ha="center", va="bottom",
           fontsize=7.15, fontweight="bold", color="#111827")

# --- Right half: Cutouts (b)-(c) on top, Shallow-Eclipse Localization (d) on bottom ---
right = gridspec.GridSpecFromSubplotSpec(2, 1, subplot_spec=outer[1],
                                          height_ratios=[1.16, 0.94], hspace=0.52)
top_cut = gridspec.GridSpecFromSubplotSpec(1, 2, subplot_spec=right[0], wspace=0.18)

ax_b = fig.add_subplot(top_cut[0])
ax_b.imshow(mean_img)
ax_b.set_title("(b) Mean F146\n(03-062925)", fontsize=6.5, fontweight="bold", pad=2.8)
ax_b.set_xticks([]); ax_b.set_yticks([])
ax_b.set_xlabel('0.5" (4.5 px)', fontsize=5.8, labelpad=1.8, color="#374151")
for sp in ax_b.spines.values():
    sp.set_edgecolor("#4B5563"); sp.set_linewidth(0.55)

ax_c = fig.add_subplot(top_cut[1])
ax_c.imshow(amp_img)
ax_c.set_title("(c) Amplitude Map\n(on-star peak)", fontsize=6.5, fontweight="bold", pad=2.8)
ax_c.set_xticks([]); ax_c.set_yticks([])
ax_c.set_xlabel('0.5" (4.5 px)', fontsize=5.8, labelpad=1.8, color="#374151")
for sp in ax_c.spines.values():
    sp.set_edgecolor("#4B5563"); sp.set_linewidth(0.55)

# Panel (d): Crisp vector horizontal bar chart matching Fig. 2 & Fig. 3
ax_d = fig.add_subplot(right[1])
cats = ["Inconclusive", "Ambiguous", "Prob. on-target", "Loc. on-target"]
vals = [12, 5, 10, 15]
pcts = [v / 42 * 100 for v in vals]
y = np.arange(len(cats))
colors = ["#94a3b8", "#A6BDDB", "#3690C0", "#045A8D"]

# Pale-orange highlight band behind the two on-target rows (25/42 = 59.5%)
ax_d.add_patch(Rectangle((0, 1.54), 22.8, 1.92, facecolor="#FDDBB0", edgecolor="none", zorder=0, alpha=0.72))

ax_d.barh(y, vals, height=0.64, color=colors, edgecolor="#1F2937", linewidth=0.45, zorder=2)
ax_d.set_yticks(y)
ax_d.set_yticklabels(cats, fontsize=6.1)
for tick, bold in zip(ax_d.get_yticklabels(), [False, False, True, True]):
    if bold:
        tick.set_fontweight("bold")
ax_d.set_xlim(0, 23.2)
ax_d.set_xticks([0, 5, 10, 15, 20])
ax_d.set_xlabel("Targets (n = 42)", fontsize=6.25, labelpad=2.0)
ax_d.set_title("(d) Shallow-Eclipse Localization (42)\n25/42 (59.5%) on-target",
               fontsize=6.4, fontweight="bold", pad=3.0, linespacing=1.18)
ax_d.grid(axis="x", color="#E5E7EB", linewidth=0.45, zorder=1)
ax_d.spines["top"].set_visible(False)
ax_d.spines["right"].set_visible(False)
ax_d.spines["left"].set_color("#4B5563")
ax_d.spines["bottom"].set_color("#4B5563")
ax_d.tick_params(axis="x", length=2.2, width=0.5)
ax_d.tick_params(axis="y", length=0)

for yi, v, p, is_hl in zip(y, vals, pcts, [False, False, True, True]):
    ax_d.text(v + 0.38, yi, f"{v} ({p:.0f}%)", va="center", ha="left",
              fontsize=5.8, fontweight=("bold" if is_hl else "normal"), color="#111827")

# Shift right subplots slightly up so (b)/(c) titles align nicely with (a) legend area
pos_b = ax_b.get_position()
pos_c = ax_c.get_position()
dy = 0.085
ax_b.set_position([pos_b.x0, pos_b.y0 + dy, pos_b.width, pos_b.height])
ax_c.set_position([pos_c.x0, pos_c.y0 + dy, pos_c.width, pos_c.height])
pos_d = ax_d.get_position()
ax_d.set_position([pos_d.x0, pos_d.y0, pos_d.width, pos_d.height + 0.055])

fig.savefig(OUT_PDF, facecolor="white")
fig.savefig(OUT_PNG, dpi=220, facecolor="white")
print("WROTE:", OUT_PDF, os.path.getsize(OUT_PDF), "bytes")
print("WROTE:", OUT_PNG, os.path.getsize(OUT_PNG), "bytes")
