<p align="center">
  <a href="https://illinisky.web.illinois.edu/"><img src="assets/illinisky_cover.svg" alt="IlliniSky animated banner: Kepler, Roman, TESS, and Vera C. Rubin Observatory streaming through AI agents into the IlliniSky Multi-Agent Harness"></a>
</p>

<h1 align="center">
  <a id="illinisky" name="illinisky" href="#illinisky"><img src="assets/logo.png" width="56" height="56" alt="IlliniSky logo" align="absmiddle"></a>
  IlliniSky<br>
  Astronomical Discovery through an Adversarially Vetted Multi-Agent Harness
</h1>

<p align="center">
  <a href="https://github.com/pmcao/illinisky/releases/latest"><img src="https://img.shields.io/badge/release-v2026.12.23-034E7B?logo=github" alt="Release v2026.12.23"></a>
  <a href="https://doi.org/10.6084/m9.figshare.35481283"><img src="https://img.shields.io/badge/DOI-10.6084%2Fm9.figshare.35481283-00629B" alt="Figshare DOI"></a>
  <a href="https://hub.valency.io/works/W_fmfgfcev"><img src="https://img.shields.io/badge/Valency%20Hub-W__fmfgfcev-5B3E96" alt="Valency Hub"></a>
  <a href="paper/IlliniSky_Dec11_2026_preprint.pdf"><img src="https://img.shields.io/badge/preprint-AAS%20v7%20(8%20pp.)-E84A27" alt="Preprint PDF"></a>
  <a href="https://skydex.org/"><img src="https://img.shields.io/badge/SkyDex-21%20PRs%20%7C%2018%20pages-13294B" alt="SkyDex Ledger"></a>
  <a href="#wis-tns-transients"><img src="https://img.shields.io/badge/WIS--TNS-4%20transients-2E7D32" alt="WIS-TNS Transients"></a>
</p>

<p align="center">
  <a href="https://illinisky.web.illinois.edu/">Technical Blog</a> ·
  <a href="#architecture">Architecture</a> ·
  <a href="#december-11-2026-evaluation">Dec 11 Results</a> ·
  <a href="#wis-tns-transients">WIS-TNS Transients</a> ·
  <a href="#case-study-pr-540-roman-lmc-variables">LMC Case Study</a> ·
  <a href="#reproducing-figures-and-tables">Reproduce</a> ·
  <a href="data/DATA_DICTIONARY.md">Data Dictionary</a> ·
  <a href="paper/IlliniSky_Dec11_2026_preprint.pdf">Preprint PDF</a>
</p>

**IlliniSky** is a small research prototype: an adversarially vetted multi-agent harness for live astronomical discovery across public space- and ground-based survey archives. Built at the [University of Illinois Urbana-Champaign](https://illinois.edu/) ([NCSA](https://www.ncsa.illinois.edu/), Center for AstroPhysical Surveys, Department of Astronomy, and Coordinated Science Laboratory), it separates batch archive analysis from local sky validation and applies six deterministic Go/No-Go checks. We record each finding and correction in a public pull-request (PR) ledger, and a human reviews each merge.

Motivated by the fresh Nancy Grace Roman Space Telescope commissioning release, we evaluated IlliniSky during a **5 h 48 min** window on **December 11, 2026 UTC** (`18:07Z`–`23:55Z`). Across that run, the harness merged **21 PRs** (`#406`–`#551`) across **18 public SkyDex pages** and logged **3 same-day follow-up or correction PRs** (`#441`, `#451`, `#453`). The IAU Transient Name Server (WIS-TNS) later registered **4 transients** from the run (`AT 2026anms`, `AT 2026anyi`, `AT 2026anyj`, `AT 2026anym`).

The December 27 revision adds a separate search of the PFAC Deep Field with the Roman Space Telescope. IlliniSky reported [SN 2026anng](https://www.wis-tns.org/object/2026anng/discovery-cert) and [SN 2026anne](https://www.wis-tns.org/object/2026anne/discovery-cert) on December 16. [R. Tata](https://www.wis-tns.org/object/2026anng/classification-cert) and [Ayan Mitra](https://www.wis-tns.org/object/2026anne/classification-cert) classified them as Type Ia at redshifts 0.577 and 0.49, respectively. [View the poster](website/supernovae/IlliniSky-PFAC.png) or [inspect the images and spectra in Figure 5](paper/figures/fig5_pfac.pdf).

The December 31 revision adds two more Type Ia supernovae. IlliniSky discovered [SN 2026aphl](https://www.wis-tns.org/object/2026aphl/discovery-cert) at redshift 0.795, and David Barkman discovered [SN 2026appe](https://www.wis-tns.org/object/2026appe/discovery-cert) at redshift 0.125. Our team classified both from Roman spectra. The revision also corrects the discovery credit to match the WIS-TNS certificates.

After that revision, our team classified a fifth Type Ia supernova, [SN 2026anre](https://www.wis-tns.org/object/2026anre/classification-cert), at redshift 0.66 from Roman prism spectra. Daniel Yoo discovered it. The preprint does not include it.

**[Read the Technical Blog (illinois.edu)](https://illinisky.web.illinois.edu/)** · **[Read the Preprint PDF (8 pages, AAS Journals v7)](paper/IlliniSky_Dec11_2026_preprint.pdf)** · **[Download Release v2026.12.23](https://github.com/pmcao/illinisky/releases/latest)**

[![IlliniSky overview: PR #540 LMC period-magnitude diagram, Roman F146 cutouts, shallow-eclipse localization, and five-layer discovery architecture](assets/fig1_overview.png)](paper/figures/fig1_architecture.pdf)

> **Figure 1.** *Top:* PR `#540` Large Magellanic Cloud (LMC) variable-star case study with `16,978` uncatalogued candidates from Roman Program 1018. The panels show the period–magnitude distribution, F146 mean and amplitude cutouts, and shallow-eclipse localization (`25/42`, `59.5%` on or probably on target). *Bottom:* IlliniSky's five-layer discovery architecture across Roman WFI, Kepler/TESS, and external cross-check feeds. Click to open the vector PDF.

---

## Architecture

IlliniSky pairs unbrokered multi-archive pixel vetting with an append-only public correction trail across five decoupled layers:

<p align="center">
  <a href="assets/illinisky_3d_layers.svg"><img src="assets/illinisky_3d_layers.svg" width="840" alt="Isometric 3D diagram of the five IlliniSky layers"></a>
</p>

> **IlliniSky layers (5).** Survey data enter at the bottom (**Layer 1**). Batch compute and local sky validation run separately (**Layer 2**). Six Go/No-Go checks reject artifacts (**Layer 3**). A public ledger records findings and corrections, and feeds corrections back to Layer 3 (**Layer 4**). A human reviews each merge before any report to WIS-TNS (**Layer 5**). Click to open the full-size SVG.

<details>
<summary><strong>Layer-by-layer specification and December 11 evidence</strong></summary>

| Layer | Role | December 11, 2026 Evidence |
|---|---|---|
| **1. Data Sources** | Ingests Roman WFI commissioning imaging/time series (`Source 1`), Kepler & TESS photometry (`Source 2`), and external alert/catalog cross-check feeds (`Source 3`). | `19/21` Roman WFI, `2/21` Kepler/TESS, `20/21` cross-check overlay |
| **2. Compute & Local Validation** | Separates heavy batch sky-tile cutouts, photometry, and light-curve scans from a lightweight local sky validation step that avoids mirroring raw archives. | Single-threaded batch scheduling; isolated merge authority |
| **3. Go/No-Go Checks (6)** | AI agents evaluate imaging quality, multi-epoch/multi-band consistency, null-control benchmarks, archive/WIS-TNS status, alert cross-checks, and on-star pixel localization. | Pass/fail verdicts logged per PR; internal thresholds remain private (Sec. 2) |
| **4. Versioned PR Ledger** | Records each new finding, null follow-up, and catalog correction as a merged PR. | `18` new findings, `1` follow-up (`#441`), `2` corrections (`#451`, `#453`) |
| **5. Human Review** | Scientists hold sole merge authority and conduct visual pixel-cutout inspection before external WIS-TNS reporting. | `21` merged SkyDex PRs → `4` WIS-TNS transients |

</details>

---

## December 11, 2026 Evaluation

IlliniSky merged 21 PRs in the window, with a peak of 10 merges in the `23Z` hour. The 18 new findings comprise transients and brightenings (`9/18`), outer Solar System movers (`3/18`), proper-motion stars and white dwarfs (`3/18`), exoplanet null limits (`2/18`), and the LMC variable catalog (`1/18`).

[![IlliniSky December 11, 2026 merge timeline, data source breakdown, and science-domain mix](assets/fig2_dec11_timeline.png)](paper/figures/fig2_dec11_timeline.pdf)

> **Figure 2.** Merge timeline across `18:07Z`–`23:55Z` (a), participation of the three public data sources (b), and science-domain distribution across the 18 new findings (c). Click to open the vector PDF.

[![IlliniSky source and audit rates alongside PR #540 LMC case-study controls with Wilson 95% confidence intervals](assets/fig3_vetting_controls.png)](paper/figures/fig3_vetting_controls.pdf)

> **Figure 3.** Source and same-day follow-up or correction shares across all 21 PRs (a) and adversarial control verification rates for PR `#540` with Wilson 95% confidence intervals (b). Click to open the vector PDF.

### WIS-TNS Transients

WIS-TNS later registered four transients from the December 11 PRs. All four carry the AT prefix, which marks a transient without a spectral classification.

| WIS-TNS Designation | Source PR | Survey / Program | Discovery Summary |
|---|---|---|---|
| **`AT 2026anms`** | PR `#450` (+ `#453`) | Roman Program 1062 (HLTDS) | Possible supernova: 6-filter transient beside a galaxy, absent 12 d prior |
| **`AT 2026anyi`** | PR `#542` | Roman Program 1020 (Ecliptic) | Possible supernova: source on faint galaxy tripled in 8 d |
| **`AT 2026anyj`** | PR `#517` | Roman Program 1089 (NGC 1433) | Transient: disk nova candidate in NGC 1433, absent 11 d prior |
| **`AT 2026anym`** | PR `#543` | Roman Program 1020 (Ecliptic) | Transient: faint source beside compact galaxy, absent 8 d prior |

<details>
<summary><strong>Full December 11, 2026 PR Ledger (21 merged PRs across 18 SkyDex pages)</strong></summary>

Machine-readable ledger: [`data/dec11_21prs_ledger.csv`](data/dec11_21prs_ledger.csv).

| PR | Merged UTC (CST) | Type | Sources | SkyDex Page | Summary |
|---|---|---|---|---|---|
| `#406` | `18:07` (`12:07`) | New finding | `R+X` | [`roman-cosmos-distant-object-ct1`](https://skydex.org/roman-cosmos-distant-object-ct1) | CT1 distant mover (~36 au), two Roman nights 26 d apart |
| `#435` | `19:15` (`13:15`) | New finding | `R+X` | [`roman-j174700-285411-microlensing-candidate`](https://skydex.org/roman-j174700-285411-microlensing-candidate) | Bulge star brightened 5x over 3 wk, achromatic IR |
| `#441` | `19:21` (`13:21`) | Follow-up | `R+X` | [`roman-cosmos-distant-object-ct1`](https://skydex.org/roman-cosmos-distant-object-ct1) | No 3rd epoch in 53 Roman programs; Rubin alert caution |
| `#450` | `19:52` (`13:52`) | New finding | `R+X` | [`roman-j035439-492257-transient`](https://skydex.org/roman-j035439-492257-transient) | 6-filter transient by galaxy, absent 12 d prior (`AT 2026anms`) |
| `#451` | `19:54` (`13:54`) | Correction | `R+X` | [`roman-j174700-285411-microlensing-candidate`](https://skydex.org/roman-j174700-285411-microlensing-candidate) | S00200 WIS-TNS status check via external mirror |
| `#453` | `20:00` (`14:00`) | Correction | `R+X` | [`roman-j035439-492257-transient`](https://skydex.org/roman-j035439-492257-transient) | T03 external catalog cross-check correction |
| `#457` | `20:15` (`14:15`) | New finding | `R+X` | [`roman-j052226-692032-hour-long-brightening`](https://skydex.org/roman-j052226-692032-hour-long-brightening) | Faint red star toward LMC: 10% flat-top 1 h flare |
| `#502` | `21:20` (`15:20`) | New finding | `K+X` | [`clarke-exobelt-opacity-limits-kepler-tess`](https://skydex.org/clarke-exobelt-opacity-limits-kepler-tess) | Exobelt null, 27 planets (title lists 29); tau 3e-5 to 4e-2 |
| `#509` | `21:52` (`15:52`) | New finding | `K` | [`tess-exomoon-trojan-limits`](https://skydex.org/tess-exomoon-trojan-limits) | Null Trojans (281 TESS planets) and moons (42); injection limits |
| `#515` | `22:09` (`16:09`) | New finding | `R+X` | [`roman-eight-distant-mover-candidates`](https://skydex.org/roman-eight-distant-mover-candidates) | Eight slow-moving candidates in Programs 1020 and 1049 |
| `#517` | `22:38` (`16:38`) | New finding | `R+X` | [`roman-j034215-471306-transient`](https://skydex.org/roman-j034215-471306-transient) | NGC 1433 disk nova candidate (Prog. 1089), absent 11 d prior (`AT 2026anyj`) |
| `#532` | `23:03` (`17:03`) | New finding | `R+X` | [`roman-j100000-023101-fast-white-dwarf-candidate`](https://skydex.org/roman-j100000-023101-fast-white-dwarf-candidate) | 23rd-mag star moved 2.4" in 22 yr (107 mas/yr, archival–Roman) |
| `#533` | `23:05` (`17:05`) | New finding | `R+X` | [`roman-hst-cosmos-faint-proper-motion-candidates`](https://skydex.org/roman-hst-cosmos-faint-proper-motion-candidates) | 47 Gaia-faint COSMOS stars moving over 22 yr (WDs, L dwarfs) |
| `#534` | `23:08` (`17:08`) | New finding | `R+X` | [`roman-1020-two-visit-object-52au`](https://skydex.org/roman-1020-two-visit-object-52au) | MOV-1020-G on two dates 8 d apart, orbit ~52 au |
| `#536` | `23:19` (`17:19`) | New finding | `R+X` | [`roman-j175114-290014-bulge-brightening-candidates`](https://skydex.org/roman-j175114-290014-bulge-brightening-candidates) | 13 bulge stars above 9 yr IR baseline (Prog. 1054) |
| `#539` | `23:30` (`17:30`) | New finding | `R+X` | [`roman-j052051-691151-pulsating-white-dwarf-candidate`](https://skydex.org/roman-j052051-691151-pulsating-white-dwarf-candidate) | Star 267 pc ahead of LMC pulses at 420 s and 330 s (Prog. 1018) |
| `#540` | `23:32` (`17:32`) | New finding | `R+X` | [`roman-lmc-short-period-variable-candidates`](https://skydex.org/roman-lmc-short-period-variable-candidates) | 16,978 uncatalogued LMC variables (case study, Sec. 4) |
| `#542` | `23:34` (`17:34`) | New finding | `R+X` | [`roman-j092338-265538-transient`](https://skydex.org/roman-j092338-265538-transient) | Source on faint galaxy tripled in 8 d (Prog. 1020; `AT 2026anyi`) |
| `#543` | `23:38` (`17:38`) | New finding | `R+X` | [`roman-j092348-265845-transient`](https://skydex.org/roman-j092348-265845-transient) | Faint transient beside compact galaxy, absent 8 d prior (`AT 2026anym`) |
| `#544` | `23:53` (`17:53`) | New finding | `R+X` | [`roman-j095945p022342-transient`](https://skydex.org/roman-j095945p022342-transient) | COSMOS 2026-12-08 transient; unreported Rubin alert match |
| `#551` | `23:55` (`17:55`) | New finding | `R+X` | [`roman-j100103p022338-transient`](https://skydex.org/roman-j100103p022338-transient) | 0.85" from z=0.73 galaxy; unreported Rubin alert match |

</details>

---

## Case Study: PR #540 Roman LMC Variables

We searched `1,462,535` stars from one night of Roman WFI Program 1018 F146 imaging and found `17,468` periodic variables (periods 5 min–19 h, median 2.7 h, F146 AB 16–24). Removing `490` catalogued variables left **`16,978` uncatalogued candidates** in six photometric classes. A null-control test gave `5` false detections against `18,496` real ones. The controls below checked the candidates. We revised the pixel criterion after inspecting cutouts, and we report both results.

| Adversarial Control | Verified / Total | Rate |
|---|---|---|
| Second-epoch confirmation (measurable) | `7,028` / `11,932` | `58.9%` |
| **Random pixel audit (revised criterion)** | **`154` / `166`** | **`92.8%`** (prior: `150/166`, `90.4%`) |
| Full-field pixel localization check | `539` / `557` | `96.8%` |
| Shallow-eclipse follow-up (on-target + probable) | `25` / `42` | `59.5%` |

<p align="center">
  <a href="paper/figures/fig4_lmc_four_cutouts.pdf"><img src="assets/fig4_lmc_four_cutouts.png" width="660" alt="Roman WFI F146 mean and amplitude-map cutouts for four highlighted PR #540 LMC variable stars"></a>
</p>

> **Figure 4.** Roman WFI F146 cutouts (`0.5"`, `4.5 px` per box) for four highlighted PR `#540` candidates spanning four photometric classes: `03-062925` ($\delta$ Scuti-like), `09-051071` (contact binary), `16-014835` (rotation/ellipsoidal), and `17-017797` (unclassified). Top: mean F146 image; bottom: variability amplitude map peaking on the central star.

---

## Reproducing Figures and Tables

Install Python dependencies (Python 3.10+):

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r scripts/requirements.txt
```

Reproduce Figures 1 (top panel) through 5, `numbers.tex`, and `dec11_21prs_stats.json` into `build/` without modifying the checked-in `paper/` artifacts:

```bash
python scripts/reproduce_all.py
```

See the [PFAC data notes](data/pfac/README.md) for the image processing and original spectra. Compile the revised AAS Journals v7 manuscript with latexmk, pdfLaTeX and BibTeX.

```bash
(cd paper && latexmk -pdf -synctex=1 -outdir=../build/latex main.tex)
```

Verify SHA-256 checksums of the checked-in artifacts.

```bash
sha256sum -c SHA256SUMS.txt
```

<details>
<summary><strong>Repository structure</strong></summary>

```text
illinisky/
├── website/                                # Standalone Illinois-style technical blog page (index.html)
├── assets/                                 # Rendered PNG figures and logo for GitHub
│   ├── illinisky_cover.svg
│   ├── logo.png
│   ├── illinisky_3d_layers.svg
│   ├── fig1_overview.png
│   ├── fig2_dec11_timeline.png
│   ├── fig3_vetting_controls.png
│   ├── fig4_lmc_four_cutouts.png
│   └── fig5_pfac.png
├── paper/
│   ├── IlliniSky_Dec11_2026_preprint.pdf   # Revised 2026-12-31 preprint PDF (8 pp.)
│   ├── main.tex                            # AAS Journals v7 LaTeX source
│   ├── refs.bib                            # BibTeX bibliography
│   ├── numbers.tex                         # LaTeX count and Wilson CI macros
│   ├── aastex701.cls, aasjournalv7.bst     # AAS Journals v7 class and style
│   └── figures/                            # Publication vector PDFs + TikZ architecture source
├── data/
│   ├── DATA_DICTIONARY.md                  # Schema and field descriptions
│   ├── dec11_21prs_ledger.csv              # 21 merged SkyDex PRs (#406-#551)
│   ├── dec11_21prs_stats.json              # Summary statistics for the Dec 11 window
│   ├── skydex_18_pages.json                # Public SkyDex metadata for the 18 pages
│   ├── pr540_lmc_classes_controls.csv      # PR #540 LMC classes and audit controls (Table 3)
│   ├── pr540_lmc_period_mag_sample.csv     # PR #540 period-magnitude scatter data (2,799 rows)
│   ├── pr540_plot_series.json              # Source JSON backing Figure 1(a)
│   ├── pfac/                               # F129 images, manifest and WIS-TNS spectra
│   └── lmc_cutouts4/                       # Highlighted star metadata and F146 .webp cutouts
├── scripts/
│   ├── requirements.txt                    # Python dependencies
│   ├── reproduce_all.py                    # Run all figure/table reproduction scripts
│   ├── build_dec11_21prs.py                # Reproduces Figures 2 & 3, numbers.tex, and stats JSON
│   ├── make_fig1_top_panel.py              # Reproduces Figure 1 top panel (PR #540 LMC overview)
│   ├── make_fig5_pfac.py                   # Reproduces Figure 5, poster and gallery frames
│   └── make_fig4_four_cutouts.py           # Reproduces Figure 4 (four F146 cutouts)
├── CITATION.cff
├── .zenodo.json
└── SHA256SUMS.txt
```

</details>

---

## Authors and Citation

### Authors

- **Ayan Mitra** ([ORCID 0000-0002-9436-8871](https://orcid.org/0000-0002-9436-8871)), Center for AstroPhysical Surveys at NCSA and Department of Astronomy, University of Illinois Urbana-Champaign *(equal contribution)*
- **Phuong M. Cao** ([ORCID 0000-0001-6028-0583](https://orcid.org/0000-0001-6028-0583)), National Center for Supercomputing Applications (NCSA) and Coordinated Science Laboratory, University of Illinois Urbana-Champaign *(equal contribution)*

### How to cite

Mitra, Ayan, and Phuong M. Cao. "*IlliniSky: Astronomical Discovery through an Adversarially Vetted Multi-Agent Harness.*" Preprint, December 23, 2026. DOI [10.6084/m9.figshare.35481283](https://doi.org/10.6084/m9.figshare.35481283).

```bibtex
@misc{MitraCao2026IlliniSky,
  author       = {Mitra, Ayan and Cao, Phuong M.},
  title        = {{IlliniSky: Astronomical Discovery through an Adversarially Vetted Multi-Agent Harness}},
  year         = {2026},
  month        = dec,
  doi          = {10.6084/m9.figshare.35481283},
  url          = {https://github.com/pmcao/illinisky},
  note         = {Equal contribution. Preprint released 2026-12-23.}
}
```

### Acknowledgments

We used NCSA's Lumen system to partially validate these findings. We thank the volunteers who suggested search targets and inspected candidate images. We acknowledge public data from NASA's Nancy Grace Roman Space Telescope (MAST/STScI), *Kepler*, TESS, Vera C. Rubin Observatory, WIS-TNS, and ESA *Gaia*.

### Image credits

Mission outreach photographs in Figure 1 retain their original NASA/STScI/Ames/MIT public-outreach credits.
