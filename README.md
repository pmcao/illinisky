# IlliniSky

**IlliniSky: Astronomical Discovery through an Adversarially Vetted Multi-Agent Harness**

Ayan Mitra ([ORCID 0000-0002-9436-8871](https://orcid.org/0000-0002-9436-8871)) and Phuong M. Cao ([ORCID 0000-0001-6028-0583](https://orcid.org/0000-0001-6028-0583)), equal contribution.  
University of Illinois Urbana-Champaign (NCSA, Center for AstroPhysical Surveys, Department of Astronomy, and Coordinated Science Laboratory).

- **Preprint (2026-12-23):** [`paper/IlliniSky_Dec11_2026_preprint.pdf`](paper/IlliniSky_Dec11_2026_preprint.pdf) (6 pages, AAS Journals v7 / `aastex701`)
- **DOI (Figshare):** [`10.6084/m9.figshare.35481283`](https://doi.org/10.6084/m9.figshare.35481283)
- **Public SkyDex pages:** [`https://skydex.org/`](https://skydex.org/) (including PR `#540` at [`skydex.org/roman-lmc-short-period-variable-candidates`](https://skydex.org/roman-lmc-short-period-variable-candidates))

## Overview

IlliniSky is an adversarially vetted multi-agent harness for live astronomical discovery across public survey archives. It separates batch analysis from a local sky validation gate, applies six deterministic Go/No-Go checks before merge, records every new finding and post-posting correction in a public pull-request (PR) ledger, and requires human merge review.

In our December 11, 2026 UTC evaluation window (`18:07Z`-`23:55Z`, 5 h 48 min), IlliniSky merged **21 PRs** (`#406`-`#551`) across **18 SkyDex pages** drawing from three public streams: Roman WFI commissioning data (19/21 PRs), Kepler and TESS photometry (2/21 PRs), and external cross-check feeds (20/21 PRs). Three PRs (`#441`, `#451`, `#453`) documented same-day public follow-up null checks or catalog corrections. Subsequent IAU Transient Name Server (WIS-TNS) reporting from these PRs yielded four certified discoveries: two possible supernovae (`AT 2026anms`, `AT 2026anyi`) and two other transients (`AT 2026anyj`, `AT 2026anym`).

As noted in Section 2 of the manuscript, internal check thresholds and vetting harness rules remain private; this repository contains the frozen December 23, 2026 preprint, LaTeX source, curated December 11 datasets, and figure/table reproduction scripts.

## Repository Structure

```text
illini-sky/
├── paper/
│   ├── IlliniSky_Dec11_2026_preprint.pdf   # Frozen 2026-12-23 preprint PDF
│   ├── main.tex                            # Frozen AAS Journals v7 LaTeX source
│   ├── refs.bib                            # Verified 14-entry BibTeX bibliography
│   ├── numbers.tex                         # LaTeX count and Wilson CI macros
│   ├── aastex701.cls, aasjournalv7.bst     # AAS Journals v7 class and style
│   └── figures/                            # Publication figures + TikZ architecture source
├── data/
│   ├── DATA_DICTIONARY.md                  # Schema and field descriptions
│   ├── dec11_21prs_ledger.csv              # 21 merged SkyDex PRs (#406-#551)
│   ├── dec11_21prs_stats.json              # Summary statistics for the Dec 11 window
│   ├── skydex_18_pages.json                # Public SkyDex metadata for the 18 pages
│   ├── pr540_lmc_classes_controls.csv      # PR #540 LMC classes and audit controls (Table 3)
│   ├── pr540_lmc_period_mag_sample.csv     # PR #540 period-magnitude scatter data (2,799 rows)
│   ├── pr540_plot_series.json              # Source JSON backing Figure 1(a)
│   └── lmc_cutouts4/                       # Highlighted star metadata and F146 .webp cutouts
├── scripts/
│   ├── requirements.txt                    # Python dependencies
│   ├── reproduce_all.py                    # Run all figure/table reproduction scripts
│   ├── build_dec11_21prs.py                # Reproduces Figures 2 & 3, numbers.tex, and stats JSON
│   ├── make_fig1_top_panel.py              # Reproduces Figure 1 top panel (PR #540 LMC overview)
│   └── make_fig4_four_cutouts.py           # Reproduces Figure 4 (four F146 cutouts)
├── CITATION.cff
├── .zenodo.json
└── SHA256SUMS.txt
```

## Reproducing Figures and Summary Statistics

Install Python dependencies (Python 3.10+):

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r scripts/requirements.txt
```

Reproduce all generated figures (`fig1_lmc_combined_top.pdf`, `fig2_dec11_timeline.pdf`, `fig3_vetting_controls.pdf`, `fig4_lmc_four_cutouts.pdf`), `numbers.tex`, and `dec11_21prs_stats.json` into `build/` without modifying the frozen `paper/` directory:

```bash
python scripts/reproduce_all.py
```

To compile the frozen manuscript from LaTeX source (requires TeX Live / `pdflatex` + `bibtex` or `tectonic`):

```bash
cd paper
pdflatex main.tex && bibtex main && pdflatex main.tex && pdflatex main.tex
```

To verify the checksums of the frozen release files:

```bash
sha256sum -c SHA256SUMS.txt
```

## Citation

If you use IlliniSky, its December 11, 2026 PR-ledger snapshot, or its figures, please cite:

```bibtex
@misc{MitraCao2026IlliniSky,
  author       = {Mitra, Ayan and Cao, Phuong M.},
  title        = {{IlliniSky: Astronomical Discovery through an Adversarially Vetted Multi-Agent Harness}},
  year         = {2026},
  month        = dec,
  doi          = {10.6084/m9.figshare.35481283},
  url          = {https://github.com/pmcao/illini-sky},
  note         = {Equal contribution. Preprint released 2026-12-23.}
}
```

## Image credits

Mission outreach photographs in Figure 1 retain their original NASA/STScI/Ames/MIT public-outreach credits.
