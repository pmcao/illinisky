import os
import numpy as np
from PIL import Image
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import argparse
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
parser = argparse.ArgumentParser(description="Reproduce Figure 4 (four PR #540 Roman WFI F146 cutouts).")
parser.add_argument("--cutouts-dir", type=Path, default=REPO_ROOT / "data" / "lmc_cutouts4")
parser.add_argument("--out-dir", type=Path, default=REPO_ROOT / "build" / "figures")
ARGS = parser.parse_args()
ARGS.out_dir.mkdir(parents=True, exist_ok=True)

DIR = str(ARGS.cutouts_dir)
OUT_PDF = str(ARGS.out_dir / "fig4_lmc_four_cutouts.pdf")
OUT_PNG = str(ARGS.out_dir / "fig4_lmc_four_cutouts.png")

# Verified metadata from highlights.csv & plot_series.json (orbital period 2*P_cat for EW)
stars = [
    ("03-062925", r"$\delta$ Sct · 1.34 h" + "\nF146 22.10"),
    ("09-051071", "Contact bin. · 9.22 h\nF146 22.30"),
    ("16-014835", "Rot./ell. · 7.31 h\nF146 20.48"),
    ("17-017797", "Uncl. · 8.40 h\nF146 20.73"),
]

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["DejaVu Sans", "Liberation Sans", "Helvetica", "Arial"],
    "font.size": 6.0,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})

fig, axes = plt.subplots(2, 4, figsize=(3.42, 1.98), facecolor="white")
fig.subplots_adjust(left=0.075, right=0.992, bottom=0.085, top=0.805, wspace=0.08, hspace=0.10)

for col, (sid, sublbl) in enumerate(stars):
    mean_im = np.asarray(Image.open(f"{DIR}/{sid}_mean.webp").convert("RGB"))
    amp_im = np.asarray(Image.open(f"{DIR}/{sid}_amp.webp").convert("RGB"))

    ax_m = axes[0, col]
    ax_m.imshow(mean_im)
    ax_m.set_title(f"{sid}\n{sublbl}", fontsize=5.2, fontweight="bold", pad=2.5, linespacing=1.12, color="#111827")
    ax_m.set_xticks([]); ax_m.set_yticks([])
    for sp in ax_m.spines.values():
        sp.set_edgecolor("#4B5563"); sp.set_linewidth(0.5)

    ax_a = axes[1, col]
    ax_a.imshow(amp_im)
    ax_a.set_xticks([]); ax_a.set_yticks([])
    ax_a.set_xlabel('0.5" (4.5 px)', fontsize=4.8, labelpad=1.6, color="#374151")
    for sp in ax_a.spines.values():
        sp.set_edgecolor("#4B5563"); sp.set_linewidth(0.5)

axes[0, 0].set_ylabel("Mean\nF146", fontsize=5.5, fontweight="bold", labelpad=3.0, color="#111827")
axes[1, 0].set_ylabel("Amp.\nmap", fontsize=5.5, fontweight="bold", labelpad=3.0, color="#111827")

fig.savefig(OUT_PDF, facecolor="white")
fig.savefig(OUT_PNG, dpi=240, facecolor="white")
print("WROTE:", OUT_PDF, os.path.getsize(OUT_PDF), "bytes")
print("WROTE:", OUT_PNG, os.path.getsize(OUT_PNG), "bytes")
