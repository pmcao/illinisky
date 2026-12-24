import json, math, os
from collections import Counter
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

import argparse
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
parser = argparse.ArgumentParser(description="Reproduce Figures 2 & 3, numbers.tex, and Dec 11 PR stats.")
parser.add_argument("--data-dir", type=Path, default=REPO_ROOT / "data")
parser.add_argument("--out-dir", type=Path, default=REPO_ROOT / "build")
ARGS = parser.parse_args()

DATA_DIR = str(ARGS.data_dir)
BASE = str(ARGS.out_dir)
FIGDIR = os.path.join(BASE, "figures")
os.makedirs(FIGDIR, exist_ok=True)

# EXACT 21 merged PRs from 2026-12-11 UTC (18:07Z - 23:55Z) provided by user
PRS = [
    # (pr, hh_mm_utc, min_since_1800, type, source_grp, prog, short_label, slug)
    (406, "18:07", 7,   "new-finding",       "Roman WFI",     "1049 (COSMOS)", "CT1 distant mover (~36 au)",     "/roman-cosmos-distant-object-ct1"),
    (435, "19:15", 75,  "new-finding",       "Roman WFI",     "1054 (Bulge)",  "J174700.75-285411.4 microlens",  "/roman-j174700-285411-microlensing-candidate"),
    (441, "19:21", 81,  "follow-up",         "Roman WFI",     "1049 (COSMOS)", "CT1 3rd-epoch null + Rubin",     "/roman-cosmos-distant-object-ct1"),
    (450, "19:52", 112, "new-finding",       "Roman WFI",     "Other Roman",   "J035439.20-492257.4 transient",  "/roman-j035439-492257-transient"),
    (451, "19:54", 114, "update/correction", "Roman WFI",     "1054 (Bulge)",  "S00200 Fink/TNS update",         "/roman-j174700-285411-microlensing-candidate"),
    (453, "20:00", 120, "update/correction", "Roman WFI",     "Other Roman",   "T03 catalogue correction",       "/roman-j035439-492257-transient"),
    (457, "20:15", 135, "new-finding",       "Roman WFI",     "1018 (LMC)",    "J052226.92-692032.8 1 h flare",  "/roman-j052226-692032-hour-long-brightening"),
    (502, "21:20", 200, "new-finding",       "Kepler & TESS", "Exoplanet",     "Clarke exobelt limits (27)",     "/clarke-exobelt-opacity-limits-kepler-tess"),
    (509, "21:52", 232, "new-finding",       "Kepler & TESS", "Exoplanet",     "TESS exomoon/Trojan (281)",      "/tess-exomoon-trojan-limits"),
    (515, "22:09", 249, "new-finding",       "Roman WFI",     "1020/1049",     "8 distant movers (1020/1049)",   "/roman-eight-distant-mover-candidates"),
    (517, "22:38", 278, "new-finding",       "Roman WFI",     "1089 (NGC1433)","J034215.88-471306.2 nova cand.", "/roman-j034215-471306-transient"),
    (532, "23:03", 303, "new-finding",       "Roman WFI",     "1049 (COSMOS)", "J100000.94+023101.1 fast WD",    "/roman-j100000-023101-fast-white-dwarf-candidate"),
    (533, "23:05", 305, "new-finding",       "Roman WFI",     "1049 (COSMOS)", "47 faint PM stars (HST-Roman)",  "/roman-hst-cosmos-faint-proper-motion-candidates"),
    (534, "23:08", 308, "new-finding",       "Roman WFI",     "1020 (Ecliptic)","MOV-1020-G (~52 au, 2 dates)",  "/roman-1020-two-visit-object-52au"),
    (536, "23:19", 319, "new-finding",       "Roman WFI",     "1054 (Bulge)",  "13 bulge stars > 9 yr baseline", "/roman-j175114-290014-bulge-brightening-candidates"),
    (539, "23:30", 330, "new-finding",       "Roman WFI",     "1018 (LMC)",    "J052051.34-691151.7 puls. WD",   "/roman-j052051-691151-pulsating-white-dwarf-candidate"),
    (540, "23:32", 332, "new-finding",       "Roman WFI",     "1018 (LMC)",    "16,978 LMC short-period var.",   "/roman-lmc-short-period-variable-candidates"),
    (542, "23:34", 334, "new-finding",       "Roman WFI",     "1020 (Ecliptic)","J092338.80+265538.6 SN cand.",  "/roman-j092338-265538-transient"),
    (543, "23:38", 338, "new-finding",       "Roman WFI",     "1020 (Ecliptic)","J092348.47+265845.5 transient", "/roman-j092348-265845-transient"),
    (544, "23:53", 353, "new-finding",       "Roman WFI",     "1049 (COSMOS)", "J095945.84+022342.1 (Rubin)",    "/roman-j095945p022342-transient"),
    (551, "23:55", 355, "new-finding",       "Roman WFI",     "1049 (COSMOS)", "J100103.52+022338.9 (Rubin)",    "/roman-j100103p022338-transient"),
]

# Cross-check feed participation from skydex_18_pages.json (live-verified)
pg = json.load(open(os.path.join(DATA_DIR, "skydex_18_pages.json")))
n_with_crosscheck = sum(1 for r in PRS if any(k in pg[r[7]]["missions_mentioned"] for k in ["Fink","Rubin","HST","Gaia","OGLE","DESI","VVV","2MASS","WISE"]))
n_fink = sum(1 for r in PRS if "Fink" in pg[r[7]]["missions_mentioned"])
n_rubin = sum(1 for r in PRS if "Rubin" in pg[r[7]]["missions_mentioned"])
n_hst_gaia = sum(1 for r in PRS if ("HST" in pg[r[7]]["missions_mentioned"] or "Gaia" in pg[r[7]]["missions_mentioned"]))

# Exact counts
n_tot = len(PRS)
n_new = sum(1 for r in PRS if r[3] == "new-finding")
n_fu  = sum(1 for r in PRS if r[3] == "follow-up")
n_cor = sum(1 for r in PRS if r[3] == "update/correction")
n_roman = sum(1 for r in PRS if r[4] == "Roman WFI")
n_kt    = sum(1 for r in PRS if r[4] == "Kepler & TESS")
n_unique_pages = len({r[7] for r in PRS})
span_min = PRS[-1][2] - PRS[0][2]  # 355 - 7 = 348 min = 5 h 48 min

# Program groups for Panel (b)
prog_counts = Counter(r[5] for r in PRS)
print("TOTAL PRs:", n_tot, "| new:", n_new, "| fu:", n_fu, "| corr:", n_cor, "| pages:", n_unique_pages)
print("Roman:", n_roman, "| Kepler&TESS:", n_kt, "| Cross-check active:", n_with_crosscheck, "| Fink:", n_fink, "| Rubin:", n_rubin, "| HST/Gaia:", n_hst_gaia)
print("Span:", span_min, "min =", span_min // 60, "h", span_min % 60, "min")
print("Programs:", dict(prog_counts))

def wilson_ci(k, n, z=1.959963984540054):
    if n == 0:
        return (0.0, 0.0, 0.0)
    p = k / n
    den = 1 + z*z/n
    c = (p + z*z/(2*n)) / den
    h = z * math.sqrt((p*(1-p) + z*z/(4*n)) / n) / den
    return (p, max(0.0, c-h), min(1.0, c+h))

def fmt_ci(ci):
    return f"[{100*ci[1]:.1f},\\,{100*ci[2]:.1f}]\\%"

# PR #540 LMC case study verified numbers (merged 2026-12-11 23:32Z)
lmc_pix_a8, lmc_pix_a7, lmc_pix_n = 154, 150, 166
lmc_strip_ok, lmc_strip_n = 539, 557
lmc_ep2_c, lmc_ep2_u, lmc_ep2_nm = 7028, 4904, 5046
lmc_ecl_loc, lmc_ecl_prob, lmc_ecl_amb, lmc_ecl_inc = 15, 10, 5, 12
lmc_ecl_n = 42

ci_new = wilson_ci(n_new, n_tot)
ci_fu_cor = wilson_ci(n_fu + n_cor, n_tot)
ci_rom = wilson_ci(n_roman, n_tot)
ci_kt = wilson_ci(n_kt, n_tot)
ci_xc = wilson_ci(n_with_crosscheck, n_tot)
ci_a8 = wilson_ci(lmc_pix_a8, lmc_pix_n)
ci_a7 = wilson_ci(lmc_pix_a7, lmc_pix_n)
ci_strip = wilson_ci(lmc_strip_ok, lmc_strip_n)
ci_ecl_on = wilson_ci(lmc_ecl_loc + lmc_ecl_prob, lmc_ecl_n)
ci_ep2 = wilson_ci(lmc_ep2_c, lmc_ep2_c + lmc_ep2_u)

# Science-domain counts among 18 new findings
# Transients/brightenings: 435, 450, 457, 517, 536, 542, 543, 544, 551 = 9
# Movers / outer Solar System: 406, 515, 534 = 3
# Proper motion / white dwarfs / stars: 532, 533, 539 = 3
# LMC variable time series: 540 = 1
# Exoplanet null limits (Kepler/TESS): 502, 509 = 2
assert 9 + 3 + 3 + 1 + 2 == n_new

# Write numbers.tex
macros = f"""% Auto-generated by build_dec11_21prs.py — STRICT 21 MERGED PRs, 2026-12-11 UTC ONLY
\\newcommand{{\\NumPrTotal}}{{{n_tot}}}
\\newcommand{{\\NumPrNew}}{{{n_new}}}
\\newcommand{{\\NumPrNewPct}}{{{100*ci_new[0]:.1f}\\%}}
\\newcommand{{\\NumPrNewCi}}{{{fmt_ci(ci_new)}}}
\\newcommand{{\\NumPrFu}}{{{n_fu}}}
\\newcommand{{\\NumPrCorr}}{{{n_cor}}}
\\newcommand{{\\NumPrAudit}}{{{n_fu + n_cor}}}
\\newcommand{{\\NumPrAuditPct}}{{{100*ci_fu_cor[0]:.1f}\\%}}
\\newcommand{{\\NumPrAuditCi}}{{{fmt_ci(ci_fu_cor)}}}
\\newcommand{{\\NumPages}}{{{n_unique_pages}}}
\\newcommand{{\\NumPrRoman}}{{{n_roman}}}
\\newcommand{{\\NumPrRomanPct}}{{{100*ci_rom[0]:.1f}\\%}}
\\newcommand{{\\NumPrKt}}{{{n_kt}}}
\\newcommand{{\\NumPrKtPct}}{{{100*ci_kt[0]:.1f}\\%}}
\\newcommand{{\\NumPrXc}}{{{n_with_crosscheck}}}
\\newcommand{{\\NumPrXcPct}}{{{100*ci_xc[0]:.1f}\\%}}
\\newcommand{{\\NumPrFink}}{{{n_fink}}}
\\newcommand{{\\NumPrRubin}}{{{n_rubin}}}
\\newcommand{{\\NumPrHstGaia}}{{{n_hst_gaia}}}
\\newcommand{{\\NumWindow}}{{5\\,h\\,48\\,min}}
\\newcommand{{\\NumLmcSearched}}{{1,462,535}}
\\newcommand{{\\NumLmcPeriodic}}{{17,468}}
\\newcommand{{\\NumLmcUncat}}{{16,978}}
\\newcommand{{\\NumLmcCat}}{{490}}
\\newcommand{{\\NumLmcShufFp}}{{5}}
\\newcommand{{\\NumLmcShufReal}}{{18,496}}
\\newcommand{{\\NumLmcEpTwoConf}}{{7,028}}
\\newcommand{{\\NumLmcEpTwoUnconf}}{{4,904}}
\\newcommand{{\\NumLmcEpTwoUnmeas}}{{5,046}}
\\newcommand{{\\NumLmcEpTwoPct}}{{{100*ci_ep2[0]:.1f}\\%}}
\\newcommand{{\\NumLmcPixEight}}{{154}}
\\newcommand{{\\NumLmcPixSeven}}{{150}}
\\newcommand{{\\NumLmcPixN}}{{166}}
\\newcommand{{\\NumLmcPixEightPct}}{{{100*ci_a8[0]:.1f}\\%}}
\\newcommand{{\\NumLmcPixEightCi}}{{{fmt_ci(ci_a8)}}}
\\newcommand{{\\NumLmcPixSevenPct}}{{{100*ci_a7[0]:.1f}\\%}}
\\newcommand{{\\NumLmcPixSevenCi}}{{{fmt_ci(ci_a7)}}}
\\newcommand{{\\NumLmcStripOk}}{{539}}
\\newcommand{{\\NumLmcStripN}}{{557}}
\\newcommand{{\\NumLmcStripPct}}{{{100*ci_strip[0]:.1f}\\%}}
\\newcommand{{\\NumLmcEclN}}{{42}}
\\newcommand{{\\NumLmcEclLoc}}{{15}}
\\newcommand{{\\NumLmcEclProb}}{{10}}
\\newcommand{{\\NumLmcEclAmb}}{{5}}
\\newcommand{{\\NumLmcEclInc}}{{12}}
\\newcommand{{\\NumLmcEclOnPct}}{{{100*ci_ecl_on[0]:.1f}\\%}}
\\newcommand{{\\NumLmcEclOnCi}}{{{fmt_ci(ci_ecl_on)}}}
"""
open(os.path.join(BASE, "numbers.tex"), "w").write(macros)

stats = {
    "window_utc": "2026-12-11 18:07Z to 23:55Z",
    "span_min": span_min,
    "pr_total": n_tot, "pr_new": n_new, "pr_followup": n_fu, "pr_correction": n_cor,
    "unique_pages": n_unique_pages,
    "roman_prs": n_roman, "kepler_tess_prs": n_kt, "crosscheck_prs": n_with_crosscheck,
    "fink_pages_prs": n_fink, "rubin_pages_prs": n_rubin, "hst_gaia_pages_prs": n_hst_gaia,
    "programs": dict(prog_counts),
}
json.dump(stats, open(os.path.join(BASE, "dec11_21prs_stats.json"), "w"), indent=2)

# PuBu palette matching Fig. 1 (cao-writing-style item 113)
PB1, PB2, PB3, PB4, PB5, PB6, PB7 = "#F1EEF6", "#D0D1E6", "#A6BDDB", "#74A9CF", "#3690C0", "#0570B0", "#034E7B"
HL, BOLTRED, BOLTDARK = "#FDDBB0", "#E21F26", "#B5121B"

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["DejaVu Sans", "Liberation Sans", "Helvetica"],
    "font.size": 8.0,
    "axes.edgecolor": "#666666",
    "axes.linewidth": 0.7,
    "axes.grid": True,
    "grid.color": "#E2E2E2",
    "grid.linewidth": 0.55,
    "xtick.color": "#444444",
    "ytick.color": "#444444",
    "legend.frameon": False,
})

# -------- FIGURE 2: 21 Merged Dec 11 PRs across 5 h 48 min & 3 Data Sources --------
fig, axes = plt.subplots(1, 3, figsize=(7.22, 2.38), gridspec_kw={"width_ratios": [1.32, 1.08, 0.96]})
fig.subplots_adjust(left=0.068, right=0.985, top=0.80, bottom=0.22, wspace=0.58)

# Panel (a): Cumulative merged PR timeline 18:00Z -> 24:00Z
ax = axes[0]
mins = np.array([r[2] for r in PRS])
hours = 18.0 + mins / 60.0
cum_tot = np.arange(1, len(PRS) + 1)
# Highlight burst hour 23:00-24:00 UTC (10 of 21 PRs!)
ax.axvspan(23.0, 24.0, color=HL, zorder=0, lw=0)
ax.step(np.concatenate([[18.0], hours]), np.concatenate([[0], cum_tot]), where="post",
        color=PB7, lw=1.6, label="Cumulative (n = 21)", zorder=3)
# Plot type-coded markers
for typ, mk, col, lbl in [
    ("new-finding", "o", PB5, "New finding (18)"),
    ("follow-up", "s", PB3, "Follow-up (1)"),
    ("update/correction", "^", BOLTDARK, "Correction (2)"),
]:
    xs = [18.0 + r[2]/60.0 for r in PRS if r[3] == typ]
    ys = [i + 1 for i, r in enumerate(PRS) if r[3] == typ]
    ax.scatter(xs, ys, marker=mk, s=26, color=col, edgecolor="black", lw=0.45, label=lbl, zorder=4)
ax.text(23.5, 2.4, "10 PRs\nin 23Z hr", ha="center", va="bottom", fontsize=5.8, fontweight="bold",
        color="#333333", bbox=dict(boxstyle="round,pad=0.14", fc="white", ec="#BBBBBB", lw=0.4, alpha=0.9))
ax.set_xlim(17.95, 24.08)
ax.set_ylim(0, 23.2)
ax.set_xticks([18, 19, 20, 21, 22, 23, 24])
ax.set_xticklabels(["18Z", "19Z", "20Z", "21Z", "22Z", "23Z", "24Z"], fontsize=6.6)
ax.set_xlabel("UTC time on Dec 11, 2026", fontsize=7.0)
ax.set_ylabel("Merged PRs", fontsize=7.0)
ax.set_title("(a) 5 h 48 min merge timeline", fontsize=7.4, fontweight="bold", loc="left", pad=5)
ax.legend(fontsize=5.8, loc="upper left", handletextpad=0.3, borderpad=0.15)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

# Panel (b): Three data sources used across the 21 PRs (non-exclusive for cross-checks)
ax = axes[1]
src_labels = ["Kepler &\nTESS", "Cross-check\nfeeds*", "Roman WFI\narchive"]
src_vals = [n_kt, n_with_crosscheck, n_roman]
src_cols = [PB3, PB5, PB7]
ys = np.arange(3)
ax.axhspan(2 - 0.36, 2 + 0.36, color=HL, zorder=0, lw=0)
ax.barh(ys, src_vals, height=0.54, color=src_cols, edgecolor="black", lw=0.45, zorder=3)
for i, v in enumerate(src_vals):
    ax.text(v + 0.45, i, f"{v}/21 ({100*v/n_tot:.0f}%)", va="center", ha="left",
            fontsize=6.2, fontweight="bold" if i == 2 else "normal")
ax.set_yticks(ys)
ax.set_yticklabels(src_labels, fontsize=6.5)
ax.get_yticklabels()[2].set_fontweight("bold")
ax.set_xlim(0, 31.0)
ax.set_xlabel("PRs using source (*overlay)", fontsize=7.0)
ax.set_title("(b) Three data sources", fontsize=7.4, fontweight="bold", loc="left", pad=5)
ax.grid(axis="y", visible=False)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

# Panel (c): 18 new findings by science class
ax = axes[2]
sc_labels = ["LMC var.\n(#540)", "Exobelt /\nmoon (null)", "Movers\n(outer SS)", "PM & WDs\n(archival)", "Transients &\nbright."]
sc_vals = [1, 2, 3, 3, 9]
sc_cols = [PB7, PB2, PB3, PB4, PB6]
yc = np.arange(len(sc_labels))
ax.axhspan(4 - 0.38, 4 + 0.38, color=HL, zorder=0, lw=0)
ax.barh(yc, sc_vals, height=0.56, color=sc_cols, edgecolor="black", lw=0.45, zorder=3)
for i, v in enumerate(sc_vals):
    ax.text(v + 0.22, i, f"{v}", va="center", ha="left", fontsize=6.5, fontweight="bold" if i == 4 else "normal")
ax.set_yticks(yc)
ax.set_yticklabels(sc_labels, fontsize=6.1)
ax.get_yticklabels()[4].set_fontweight("bold")
ax.set_xlim(0, 11.4)
ax.set_xlabel("New findings (n = 18)", fontsize=7.0)
ax.set_title("(c) Science-domain mix", fontsize=7.4, fontweight="bold", loc="left", pad=5)
ax.grid(axis="y", visible=False)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

for ext in ("pdf", "png"):
    fig.savefig(os.path.join(FIGDIR, f"fig2_dec11_timeline.{ext}"), dpi=260)
plt.close(fig)

# -------- FIGURE 3: Verification & Control Outcomes (Dec 11 PRs Only, Wilson 95% CIs) --------
fig, axes = plt.subplots(1, 2, figsize=(7.22, 2.24), gridspec_kw={"width_ratios": [1.05, 1.15]})
fig.subplots_adjust(left=0.20, right=0.98, top=0.79, bottom=0.24, wspace=0.72)

# Panel (a): Dec 11 PR composition & cross-check coverage (n = 21)
rows_a = [
    ("Roman WFI primary\nPRs (19/21)", n_roman, n_tot, PB7, True),
    ("Cross-check feeds\ninvoked* (20/21)", n_with_crosscheck, n_tot, PB5, False),
    ("New finding PRs\n(18/21)", n_new, n_tot, PB4, False),
    ("Follow-up + update\nPRs (#441,#451,#453)", n_fu + n_cor, n_tot, BOLTDARK, True),
]
ax = axes[0]
ya = np.arange(len(rows_a))[::-1]
for idx, (lbl, k, n, col, hi) in enumerate(rows_a):
    p, lo, hi_ci = wilson_ci(k, n)
    if hi:
        ax.axhspan(ya[idx] - 0.36, ya[idx] + 0.36, color=HL, zorder=0, lw=0)
    ax.errorbar(100*p, ya[idx], xerr=[[100*(p-lo)], [100*(hi_ci-p)]],
                fmt="o", color=col, ecolor="#333333", elinewidth=1.0, capsize=2.8,
                markersize=5.6, markeredgecolor="black", markeredgewidth=0.45, zorder=4)
    xpos = 100*lo - 2.5 if p > 0.70 else 100*hi_ci + 2.5
    ha = "right" if p > 0.70 else "left"
    ax.text(xpos, ya[idx], f"{100*p:.1f}%", va="center", ha=ha, fontsize=6.4, fontweight="bold" if hi else "normal")
ax.set_yticks(ya)
ax.set_yticklabels([r[0] for r in rows_a], fontsize=6.5)
ax.set_xlim(-2, 106)
ax.set_xlabel("Share of Dec 11 PRs (%, n = 21)", fontsize=7.0)
ax.set_title("(a) Source & audit rates", fontsize=7.4, fontweight="bold", loc="left", pad=5)
ax.grid(axis="y", visible=False)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

# Panel (b): PR #540 LMC Case Study controls (Dec 11, 2026)
rows_b = [
    ("Full-field check\n(539/557 on-star)", lmc_strip_ok, lmc_strip_n, PB7, False),
    ("Revised criterion\n(154/166 on-star)", lmc_pix_a8, lmc_pix_n, PB6, True),
    ("Prior criterion\n(150/166 on-star)", lmc_pix_a7, lmc_pix_n, PB4, False),
    ("Shallow eclipses,\non-star/prob. (25/42)", lmc_ecl_loc + lmc_ecl_prob, lmc_ecl_n, PB5, False),
    ("Second-epoch meas.\nconfirmed (7,028/11,932)", lmc_ep2_c, lmc_ep2_c + lmc_ep2_u, PB3, False),
]
ax = axes[1]
yb = np.arange(len(rows_b))[::-1]
for idx, (lbl, k, n, col, hi) in enumerate(rows_b):
    p, lo, hi_ci = wilson_ci(k, n)
    if hi:
        ax.axhspan(yb[idx] - 0.36, yb[idx] + 0.36, color=HL, zorder=0, lw=0)
    ax.errorbar(100*p, yb[idx], xerr=[[100*(p-lo)], [100*(hi_ci-p)]],
                fmt="s", color=col, ecolor="#333333", elinewidth=1.0, capsize=2.8,
                markersize=5.2, markeredgecolor="black", markeredgewidth=0.45, zorder=4)
    xpos = 100*lo - 2.2 if p > 0.85 else 100*hi_ci + 2.2
    ha = "right" if p > 0.85 else "left"
    ax.text(xpos, yb[idx], f"{100*p:.1f}%", va="center", ha=ha, fontsize=6.4, fontweight="bold" if hi else "normal")
ax.set_yticks(yb)
ax.set_yticklabels([r[0] for r in rows_b], fontsize=6.3)
ax.set_xlim(38, 102)
ax.set_xlabel("Verified fraction with Wilson 95% CI (%)", fontsize=7.0)
ax.set_title("(b) PR #540 LMC case-study audits", fontsize=7.4, fontweight="bold", loc="left", pad=5)
ax.grid(axis="y", visible=False)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

for ext in ("pdf", "png"):
    fig.savefig(os.path.join(FIGDIR, f"fig3_vetting_controls.{ext}"), dpi=260)
plt.close(fig)
print("Saved fig2_dec11_timeline and fig3_vetting_controls + numbers.tex + stats json")
