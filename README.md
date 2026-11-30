# Copula-Based Regionalization of Drought-to-Flood Transitions

**Toolkit version:** 3.0 (2026-11-28)  
**Last updated:** 2026-11-29 22:42  
**Current scientific status:** Revision required after WRR rejection; see `05_documents/wrr_review_report.md`.

## Question

How does drought severity relate to the time until a subsequent threshold-defined flood in gauged HYSETS catchments, and can that copula dependence structure be regionalized to ungauged catchments using catchment attributes?

The saved workflow evaluates 1,688 candidate catchments, retains 152 under the current Step 2 criteria, fits Clayton, Gumbel, and Frank copulas, and compares robust regression with hybrid attribute–copula k-nearest-neighbor regionalization. The current evidence supports computational exploration of parameter transfer, not yet a validated operational flood-prediction system.

## Data

Raw HYSETS/Caravan streamflow files are not included. The saved processed matrix and derived outputs are included. Provider URLs, access dates, licences, units, and known gaps remain incomplete and must be filled before handover.

| Dataset | Location | Period | Units / CRS | Licence / access | Checksum / known gaps |
|---|---|---|---|---|---|
| Raw HYSETS streamflow | External; set `HYSETS_STREAMFLOW_DIR` | Acquisition target: 1981–2016 | Not recorded | Not recorded; external files required | Not included; no checksum available |
| CARAVAN/HYSETS attributes | `01_data/external/hysets_attributes_caravan.csv` | Not recorded | 216 columns; units not documented here | Not recorded | SHA-256 `DFF1D646ED2FD6C4686DC313B31D579FF86420FBF8FF333A2D666519CA5C3C7F`; 12,162 rows |
| Streamflow coverage summary | `01_data/processed/hysets_streamflow_summary.csv` | Record-specific | Dates and counts | Local derived file | SHA-256 `D859E092CF25FE87F1FE3EFCA04CBD672B6189DA9DBAF6857D79CD0892CE7D54`; 12,162 rows; unnamed index column |
| HYSETS basin shapefile | `01_data/external/hysets_shapefile/` | Not recorded | CRS not recorded; `.prj` absent | Not recorded | Four-component shapefile; checksums below |
| Processed streamflow matrix | `01_data/processed/step01_q_1688_qdf.RData` | 1981-01-01 to 2016-12-31 | Streamflow units not recorded | Local processed file | SHA-256 `4EA8613CAAA579D78E8536F70DCF1A885267D421A4623774D24F3D28267D514C`; 13,149 dates × 1,688 catchments; `catnames` repaired and original archived |

Shapefile component SHA-256 values:

- `.shp`: `7E911A81A930C632E2992B0D9C662976DDEB438EBDF6E453F97A2FFDBF89665E`
- `.shx`: `55AE883EAB2107AEF1CED8DA402DF7456E41AAE426BCC7C2B2C4EBC16438FC22`
- `.dbf`: `14711DD60DCB874769FFBAF92526A5A1FA19BA61623419854DC289EC69C16092`
- `.cpg`: `09FC313075748CE8EAD962229ED89C919D5A9FF71974EE725A0B48BB87D975A2`

### Main generated datasets

| File | Rows | Purpose |
|---|---:|---|
| `03_results/step02-d2f/d2f_results.csv` | 1,688 | Basin-level event counts, dependence measures, copula fits, and inclusion flag |
| `03_results/step02-d2f/d2f_suitable.csv` | 152 | Catchments retained by the saved Step 2 criteria |
| `03_results/step03-attributes/selected_attributes.csv` | 152 | Selected catchment attributes; 29 predictors plus `gauge_id` |
| `03_results/step05-knn/*_loocv.csv` | 55 / 55 / 152 | Clayton / Gumbel / Frank k-NN LOOCV outputs |
| `03_results/step06-loco/frank_all_predictions.csv` | 98 | Frank LOCO predictions for two methods |
| `03_results/step07-gof/copula_gof_all_basins.csv` | 456 | Three copula families × 152 basins |
| `03_results/step06-loco/frank_looc_sensitivity.csv` | 80 | Exploratory Frank LOCO sensitivity results |

## Setup

The recorded environment is in `02_scripts/session_info.txt`.

- R 4.4.1 or a compatible R installation.
- R packages listed in `02_scripts/session_info.txt`; `rmarkdown` and Pandoc are required to render notebooks.
- Python 3.13.9 is optional and only needed for the toolkit dashboard generator.
- External raw HYSETS streamflow is required only to rerun Stage 1.

There is no `renv.lock` yet. `02_scripts/session_info.txt` is an environment snapshot, not a lockfile.

## Run

Run all commands from the project root. `02_scripts/00_config.R` is the authoritative source for paths, thresholds, windows, seeds, and output directories.

### Check saved-input prerequisites without running analyses

```powershell
Rscript 02_scripts/run_all.R --from 2 --to 7 --check
```

### Run stages 2–7 from the saved processed streamflow matrix

```powershell
Rscript 02_scripts/run_all.R --from 2 --to 7
```

This reruns scientific stages and can overwrite results and figures. Review `PROJECT_STATUS.md` and `05_documents/wrr_review_report.md` first.

### Run the full pipeline including raw-data preparation

Set the external streamflow folder, then run:

```powershell
$env:HYSETS_STREAMFLOW_DIR = "F:/Datasets/Caravan_2025/timeseries/hysets"
Rscript 02_scripts/run_all.R
```

The folder must contain the legacy `hysets_<station>.csv` daily files. `01_data/raw/` is intentionally absent because no raw streamflow files are bundled.

### Stage map

| Stage | Script(s) | Main outputs |
|---|---|---|
| 1 | `02_scripts/01_prepare_streamflow.Rmd` | `01_data/processed/hysets_streamflow_summary.csv`; `01_data/processed/step01_q_1688_qdf.RData` |
| 2 | `02_scripts/02_diagnose_d2f.Rmd` | `03_results/step02-d2f/d2f_results.csv`; `d2f_suitable.csv` |
| 3 | `02_scripts/03_select_attributes.Rmd` | `03_results/step03-attributes/selected_attributes.csv` |
| 4 | `02_scripts/04a_robust_regression_gumbel.Rmd`; `04b_robust_regression_frank.Rmd`; `04c_robust_regression_clayton.Rmd` | `03_results/step04-robust-regression/`; `04_figures/step04-robust-regression/` |
| 5 | `02_scripts/05a_knn_gumbel.Rmd`; `05b_knn_clayton.Rmd`; `05c_knn_frank.Rmd` | `03_results/step05-knn/`; `04_figures/step05-knn/` |
| 6 | `02_scripts/06a_loco_gumbel.Rmd`; `06b_loco_clayton.Rmd`; `06c_loco_frank.Rmd` | `03_results/step06-loco/`; `04_figures/step06-loco/` |
| 7 | `02_scripts/07_copula_gof.Rmd` | `03_results/step07-gof/`; `04_figures/step07-gof/` |

Rendered HTML notebooks are written to `03_results/rendered/`.

### Figure and table helpers

```powershell
Rscript 02_scripts/10_plot_copula_contours.R
Rscript 02_scripts/11_plot_study_area.R
Rscript 02_scripts/12_summarize_copulas.R
Rscript 02_scripts/13_summarize_attributes.R
```

These helpers write only to configured result and figure directories.

### Dashboard

The generated dashboard is `index.html` at the project root. It is generated from the project records and actual directory; do not hand-edit it. To regenerate after record changes:

```powershell
python 00_project-info/standards/update_dashboard.py --root .
```

## Outputs

| Output | Location | Check |
|---|---|---|
| Processed streamflow and summary | `01_data/processed/` | RData dimensions and CSV row counts |
| D2F results and selected basins | `03_results/step02-d2f/` | CSV parse and row-count checks |
| Selected attributes | `03_results/step03-attributes/` | CSV parse and row-count check |
| Robust regression models and diagnostics | `03_results/step04-robust-regression/` | Saved files inspected; not rerun during migration |
| k-NN grid search, LOOCV, and diagnostics | `03_results/step05-knn/` | CSV parse and row-count checks; not rerun during migration |
| LOCO validation | `03_results/step06-loco/` | Partial outputs inspected; not rerun during migration |
| Copula goodness-of-fit | `03_results/step07-gof/` | CSV parse and row-count checks; not rerun during migration |
| Publication figures | `04_figures/publication/` | `FIGURES.md`; visual QC not performed |
| Working and diagnostic figures | `04_figures/working/` and stage folders | `FIGURES.md`; visual QC not performed |
| Tables | `03_results/tables/` | Includes attribute summary CSV/HTML and S1/S2 duplicate archived copies |
| Current manuscript and supplement | `05_documents/` | Latest submitted versions promoted; revision required |
| WRR decision and review brief | `05_documents/wrr_decision_letter.md`; `05_documents/wrr_review_report.md` | Reviewer concerns summarized |
| Prior-art search and novelty assessment | `05_documents/prior_art_search.md`; `05_documents/prior_art_search.docx` | 42-query OpenAlex search, 3,581 unique records, 42 DOI-verified references |
| Scopus/WoS replay playbook | `05_documents/scopus_wos_query_playbook.md` | Ready-to-paste `TITLE-ABS-KEY` and `TS=` strings; results log template |
| Dashboard | `index.html` | Generated from project records; links and counts verified |
| Bibliography and literature | `06_references/` | Machine-specific bibliography paths removed |
| Superseded submission and conceptual material | `07_archive/` | Retained for audit; not current evidence |

## Structure

| Path | Purpose |
|---|---|
| `01_data/` | External source data and regenerable processed data |
| `02_scripts/` | Configuration, entry point, stage notebooks, and figure/table helpers |
| `03_results/` | Tables, model objects, metrics, and rendered notebooks |
| `04_figures/` | Publication, working, and stage diagnostic figures |
| `05_documents/` | Current manuscript, supplement, WRR decision, and review brief |
| `06_references/` | Bibliography and permitted literature |
| `07_archive/` | Rejected submission, older drafts, legacy code, and pre-repair data |

```text
.
├── 00_project-info/
│   ├── standards/
│   ├── migration_manifest.csv
│   ├── data_repair_log.csv
│   └── integrity_manifest.csv
├── 01_data/
│   ├── external/
│   └── processed/
├── 02_scripts/
│   ├── 00_config.R
│   ├── run_all.R
│   ├── session_info.txt
│   └── stage and figure scripts
├── 03_results/
│   ├── step02-d2f/
│   ├── step03-attributes/
│   ├── step04-robust-regression/
│   ├── step05-knn/
│   ├── step06-loco/
│   ├── step07-gof/
│   └── tables/
├── 04_figures/
│   ├── publication/
│   ├── working/
│   └── stage folders
├── 05_documents/
├── 06_references/
├── 07_archive/
├── README.md
├── PROJECT_STATUS.md
├── RUN_SUMMARY.md
├── FIGURES.md
├── .lintr
├── index.html
└── d2f_copula.code-workspace
```

## Manual steps and limitations

- Raw HYSETS acquisition requires the external folder configured through `HYSETS_STREAMFLOW_DIR`.
- Stage 1 source provenance was repaired so `catnames` is defined and saved consistently with the retained matrix columns; the saved identifier vector was also repaired and the original RData archived.
- The saved Step 2 full-results file was repaired by merging the 152 populated suitable-basin rows into matching rows; the original inconsistent CSVs are archived and the repair is logged.
- Legacy Step 2 and Step 7 sources used different event definitions. `02_scripts/00_config.R` now aligns both to the submitted Q30/90-day definition and `p_tau < 0.15`; saved outputs still require a provenance-verifying rerun.
- Step 6 recomputes regression and k-NN models instead of consuming Step 4/Step 5 outputs. A single-producer refactor remains future work.
- The hybrid k-NN validation uses held-out Kendall's tau. A leakage-free ungauged-basin procedure is still required.
- Step 6 output coverage remains incomplete in the saved results: Gumbel has 19 evaluated basins, Frank has 49/46 method-specific predictions, and Clayton metrics are absent.
- The WRR submission was rejected. `05_documents/wrr_review_report.md` records the required scientific revision sequence.
- Several publication figures are manually assembled or renamed from working outputs. `FIGURES.md` marks all entries draft until source and F8 checks pass.
- A full end-to-end rerun, provenance/licence audit, figure quality gate, and dependency-lock creation were not performed during the folder migration.
