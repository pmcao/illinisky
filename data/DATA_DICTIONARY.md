# Data Dictionary: IlliniSky December 11, 2026 UTC Release

The [PFAC images and spectra](pfac/README.md) support the December 27 revision and Figure 5. All other files under `data/` correspond to the December 11, 2026 UTC evaluation window (18:07Z-23:55Z; 5 h 48 min; 21 merged SkyDex PRs `#406`-`#551` across 18 public SkyDex pages).

## Top-level data files

1. `dec11_21prs_ledger.csv` (21 rows)
   - `pr_number`: Merged SkyDex pull request number (`#406` to `#551`).
   - `merged_utc_and_cst_2026_12_11`: Merge timestamp on 2026-12-11 (`HH:MM` UTC and CST).
   - `pr_type`: `New finding` (18), `Follow-up` (1), or `Correction` (2).
   - `source_codes`: Public data source flags (`R` = Roman WFI, `K` = Kepler/TESS, `X` = external cross-check feeds).
   - `skydex_slug`: Short SkyDex finding identifier.
   - `outcome_summary`: One-line summary matching Table 2 in the manuscript.

2. `dec11_21prs_stats.json`
   - Machine-readable summary counts for the December 11 window (`span_min`, PR counts by type and data source, unique page count, and Roman program breakdown).

3. `skydex_18_pages.json`
   - Public metadata snapshot for the 18 SkyDex pages referenced by the 21 PRs (`prs`, `title`, `meta_desc`, `missions_mentioned`, `dec11_followups`, and text snippet). Used by `scripts/build_dec11_21prs.py` to compute external cross-check feed participation.

4. `pr540_lmc_classes_controls.csv` (12 rows)
   - `category_or_control`: PR `#540` photometric class or adversarial control name (Table 3).
   - `count_or_ratio`: Candidate count or confirmed/total fraction.
   - `share_or_note`: Percentage share or metric note.

5. `pr540_lmc_period_mag_sample.csv` (2,799 rows)
   - Subsampled PR `#540` LMC variable star catalog backing Figure 1(a).
   - Columns: `series_label`, `period_hours`, `f146_mag_ab`.

6. `pr540_plot_series.json`
   - Source JSON series backing `pr540_lmc_period_mag_sample.csv` and Figure 1(a).

## PR #540 Roman WFI F146 cutouts (`data/lmc_cutouts4/`)

- `highlights.csv`: Photometric, period, and pixel-localization metadata for 7 highlighted PR `#540` LMC candidates (including the 4 stars plotted in Figure 4).
- `<star_id>_mean.webp` and `<star_id>_amp.webp`: Real Roman WFI F146 mean-image and variability amplitude-map cutouts (0.5" / 4.5 px) for the 4 highlighted stars in Figure 4: `03-062925` (delta Scuti-like), `09-051071` (contact binary), `16-014835` (rotation/ellipsoidal), and `17-017797` (unclassified).
