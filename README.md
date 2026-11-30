# Copula-Based Regionalization of Drought-to-Flood Transitions

**Toolkit version:** 3.0 (2026-11-28)  
**Last updated:** 2026-11-30 17:19
**Current scientific status:** Revision required after WRR rejection; see `05_documents/wrr_review_report.md`.

## Question

Does retrospective drought-to-flood dependence add calibrated, issue-time information for predicting hydrological flood onset in pseudo-ungauged catchments beyond catchment attributes, antecedent meteorological state, seasonality, and a matched direct probabilistic model—and over what spatial, temporal, and hydroclimatic domain does any added value transfer?

The project is being revised from retrospective copula-parameter regionalization to a leakage-free, issue-time-causal hindcast study. `05_documents/wrr_revision_design.md` is the authoritative proposed protocol: exactly three objectives, a response-independent cohort and issue schedule, target-available predictors, causal donor histories, nested spatial-block rolling-origin validation, proper scores, and a non-overlapping external test. The legacy 1,688/152-catchment analysis and its target-tau k-NN are retained as historical diagnostics, not as validated evidence for the revised question.

## Data

The local source tree is `D:/Datasets/Caravan_2025/`. It contains 12,162 HYSETS daily CSV files with streamflow **and** meteorological forcing, three HYSETS attribute tables, basin boundaries, and six non-HYSETS source groups. The revised pipeline should read these files directly rather than rely on the historical 1,688-catchment processed matrix. A read-only inventory and variable QC are produced under `03_results/data-audit/` by `02_scripts/21_audit_caravan_sources.R` and `02_scripts/22_check_caravan_variables.R`.

| Dataset | Location | Period | Units / CRS | Licence / access | Checksum / known gaps |
|---|---|---|---|---|---|
| HYSETS daily streamflow + forcing | `D:/Datasets/Caravan_2025/timeseries/hysets/` | 1951-01-01 to 2023-12-30; 26,662 daily rows per file | Streamflow mm/d; precipitation/PET mm/d; temperature/dewpoint degrees C; SWE mm; radiation W/m2; pressure kPa; wind m/s; soil moisture m3/m3 | Local read-only source; dataset-specific redistribution licence still requires verification | Per-file MD5 fingerprints in `03_results/data-audit/hysets_timeseries_files.csv`; full coverage/missingness audit in progress |
| HYSETS Caravan climate attributes | `D:/Datasets/Caravan_2025/attributes/hysets/attributes_caravan_hysets.csv` | 12,162 rows × 15 columns; static climate summaries | Units defined by Caravan metadata/processing code | Local source | Inventory and ID-match audit under `03_results/data-audit/` |
| HYSETS HydroATLAS attributes | `D:/Datasets/Caravan_2025/attributes/hysets/attributes_hydroatlas_hysets.csv` | 12,162 rows × 197 columns; static physiographic/climate attributes | HydroATLAS variable-specific units | Local source | Audit streamflow-derived candidates before pseudo-ungauged use |
| HYSETS gauge metadata | `D:/Datasets/Caravan_2025/attributes/hysets/attributes_other_hysets.csv` | 12,162 rows × 6 columns; static | Latitude/longitude in decimal degrees; area in km2 | Local source | Contains gauge name, country, coordinates, and area; no explicit regulation field found |
| HYSETS basin boundaries | `D:/Datasets/Caravan_2025/shapefiles/hysets/` | Static | `.prj` absent in the local source; CRS must be resolved before distance/buffer calculations | Local source | `.shp`, `.shx`, `.dbf`, `.cpg` present; geometry/CRS audit under `03_results/data-audit/` |
| External source groups | `D:/Datasets/Caravan_2025/{timeseries,attributes,shapefiles}/{camels,camelsaus,camelsbr,camelscl,camelsgb,lamah}/` | Source-specific | Harmonization required | Local source | 3,797 files total; CAMELS has 671 files, of which 641 station numbers overlap HYSETS; 30 remain after exact ID/coordinate screening. Remove boundary/signature overlap before use |
| Historical processed streamflow matrix | `01_data/processed/step01_q_1688_qdf.RData` (historically recorded) | 1981-01-01 to 2016-12-31 | Legacy units not recorded in project README | Local historical derived file | Currently absent from this working tree; legacy diagnostic only |

### Variables confirmed in the local HYSETS files

Each daily CSV contains 42 columns and 26,662 rows spanning 1951-01-01 to 2023-12-30: date, streamflow, dewpoint min/mean/max, two PET products, SWE min/mean/max, solar and thermal radiation min/mean/max, pressure min/mean/max, temperature min/mean/max, precipitation, U/V wind min/mean/max, and ERA5-Land volumetric soil water for 0–7, 7–28, 28–100, and 100–289 cm. Caravan's local processing code documents area-normalized streamflow in mm/d and local-time alignment of ERA5-Land daily aggregates. Reanalysis publication latency remains to be enforced for issue-time prediction. The full audit finds 1,757 catchments with complete streamflow and core forcing in 1981–2016, 2,430 with at least 90% streamflow completeness in that window, and 3,188 with no streamflow there. These are coverage counts, not a final eligible cohort.

### Historical local assets

The following legacy checksums remain recorded for audit, but the files are not currently present under `01_data/`:

- HYSETS attribute CSV: SHA-256 `DFF1D646ED2FD6C4686DC313B31D579FF86420FBF8FF333A2D666519CA5C3C7F`; 12,162 rows and 216 columns.
- Streamflow coverage summary: SHA-256 `D859E092CF25FE87F1FE3EFCA04CBD672B6189DA9DBAF6857D79CD0892CE7D54`; 12,162 rows.
- Historical 1,688-catchment matrix: SHA-256 `4EA8613CAAA579D78E8536F70DCF1A885267D421A4623774D24F3D28267D514C`; 13,149 dates.

The local Caravan `code/LICENSE` is BSD-3-Clause for code. It does not establish redistribution rights for every dataset. Obtain the original Caravan/HYSETS/CAMELS dataset licence and source metadata before redistribution or publication of derived data.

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
$env:HYSETS_STREAMFLOW_DIR = "D:/Datasets/Caravan_2025/timeseries/hysets"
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
| Source audit | `02_scripts/21_audit_caravan_sources.R`; `02_scripts/22_check_caravan_variables.R` | `03_results/data-audit/`; read-only inventory, coverage, schema, overlap, and variable QC |

Rendered HTML notebooks are written to `03_results/rendered/`.

### Audit the local Caravan/HYSETS source tree

```powershell
Rscript 02_scripts/21_audit_caravan_sources.R
Rscript 02_scripts/22_check_caravan_variables.R
```

The default source root is `D:/Datasets/Caravan_2025`; set `CARAVAN_SOURCE_DIR` to override it. These audit scripts do not select the revised cohort or extract events.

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
| Local source audit | `03_results/data-audit/` | Per-file coverage/schema/MD5 inventory, variable QC, attribute joins, shapefile checks, overlap, and external-source inventory |
| Current WRR revision protocol | `05_documents/wrr_revision_design.md` | Three objectives, novelty wording, data contract, validation design, metrics, and acceptance gates; proposed, not executed |
| Local data assessment | `05_documents/local_data_assessment.md` | Maps the local Caravan/HYSETS source tree to the revised data requirements and identifies remaining gaps |
| Protocol review package | `05_documents/protocol-review/` | Plain-language summary, full protocol, Pele flowcharts with playground links, and approval checklist; draft for review |
| Legacy manuscript and supplement | `05_documents/` (historically recorded) | Revision required; active files are currently absent from this working tree |
| WRR decision and review brief | `05_documents/wrr_decision_letter.md`; `05_documents/wrr_review_report.md` | Reviewer concerns summarized |
| Prior-art search and novelty assessment | `05_documents/prior_art_search.md`; `05_documents/prior_art_scopus_wos_validation.md`; matching DOCX files | OpenAlex plus completed Scopus/WoS IP searches: 18 broad queries, 5 surgical novelty tests, 882 unique subscription records, and a validation-centric redesign |
| Scopus/WoS query evidence | `03_results/prior-art/subscription_*.csv`; `05_documents/scopus_wos_query_playbook.md` | Exact query strings, counts, result URLs where available, de-duplicated metadata, and closest-prior-art shortlists |
| Dashboard | `index.html` | Generated from project records; links and counts verified |
| Bibliography and literature | `06_references/` | Machine-specific bibliography paths removed |
| Superseded submission and conceptual material | `07_archive/` | Retained for audit; not current evidence |

## Structure

| Path | Purpose |
|---|---|
| `01_data/` | External source data and regenerable processed data |
| `02_scripts/` | Configuration, entry point, stage notebooks, and figure/table helpers |
| `03_results/` | Tables, model objects, metrics, source audits, and rendered notebooks |
| `04_figures/` | Publication, working, and stage diagnostic figures |
| `05_documents/` | Proposed WRR revision protocol, prior-art evidence, and historical manuscript/review records |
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
- The hybrid k-NN validation uses held-out Kendall's tau. The revised protocol replaces this with matched dependence-augmented and direct models; observed-target-tau k-NN is only a target-informed diagnostic.
- Spatial validation alone is insufficient for issue-time claims. The revised design requires rolling origins and donor outcome windows completed before the forecast issue time.
- Step 6 output coverage remains incomplete in the saved results: Gumbel has 19 evaluated basins, Frank has 49/46 method-specific predictions, and Clayton metrics are absent.
- The WRR submission was rejected. Historical records reference `05_documents/wrr_review_report.md`, but that file and the active manuscript are absent from the current working tree; restore them before manuscript revision.
- The revised protocol in `05_documents/wrr_revision_design.md` is proposed only. No revised issue-time dataset, nested validation, model fit, score, or external transfer result has been produced.
- The documented `01_data/` directory is currently absent, but the user-identified local source tree is available at `D:/Datasets/Caravan_2025/`. Verify coverage, IDs, licences, units, CRS, and source metadata before implementing the revised pipeline.
- The HYSETS shapefile has no `.prj`; do not compute metric buffers or claim a CRS until it is resolved. No explicit regulation attribute was found in the three local HYSETS attribute tables.
- The local code licence does not establish dataset redistribution rights. Obtain dataset-specific licences/info files before sharing derived products.
- Several publication figures are manually assembled or renamed from working outputs. `FIGURES.md` marks all entries draft until source and F8 checks pass.
- A full end-to-end rerun, provenance/licence audit, figure quality gate, and dependency-lock creation were not performed during the folder migration.
