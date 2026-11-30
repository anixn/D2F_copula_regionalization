# Project Status

**Last updated:** 2026-11-30 09:05  
**Subtitle:** Copula-based regionalization of drought-to-flood transitions in HYSETS catchments  
**Overall status:** In progress  
**Current stage:** Validate  
**Last working session:** 20261129

## 1. What is this study about?

- **Summary:** The project extracts hydrological drought events and subsequent threshold-defined flood events from daily streamflow, links them into drought-to-flood transition pairs, fits Clayton/Gumbel/Frank copulas, and investigates whether catchment attributes can regionalize copula parameters to ungauged basins.
- **Research question:** Can the dependence between drought severity and transition duration be transferred from gauged HYSETS catchments to ungauged catchments using robust regression or hybrid attribute–copula k-nearest-neighbor methods?

## 2. Research objectives

1. Build a traceable workflow from raw streamflow to basin-level D2F pairs and copula parameters.
2. Compare robust regression and hybrid k-NN for regionalizing Clayton, Gumbel, and Frank copula parameters.
3. Evaluate spatial transfer with LOCO cross-validation and copula goodness-of-fit.
4. Revise the manuscript so its claims match the variables, validation design, and evidence actually available.

## 3. Overall project status

| Stage | Status | Evidence |
|---|---|---|
| Research design | In progress | `05_documents/wrr_review_report.md` summarizes rejection and required conceptual revisions |
| Data acquisition and preparation | In progress | `01_data/processed/step01_q_1688_qdf.RData`; raw data and provenance remain external/incomplete |
| Analysis and modelling | In progress | Saved Step 4 and Step 5 model objects, diagnostics, and LOOCV tables |
| Validation and uncertainty | Blocked | Step 6 outputs are partial; Step 2/Step 7 event parameters differ; target-tau availability is unresolved |
| Figures, tables, and manuscript | In progress | `04_figures/`, `03_results/tables/`, and `05_documents/` contain submission-era products requiring revision |

| Evidence area | State |
|---|---|
| Computational work | Executed as legacy outputs; not independently reproduced during migration |
| Scientific validation | Not assessed; reviewer concerns remain open |
| Interpretation and documentation | In progress |

## 4. Project metrics

| Metric | Value | Source |
|---|---|---|
| Candidate catchments | 1,688 | `03_results/step02-d2f/d2f_results.csv` |
| Catchments retained by saved Step 2 criteria | 152 (9.0% of candidates) | `03_results/step02-d2f/d2f_suitable.csv` |
| Selected catchment predictors | 29 | `03_results/step03-attributes/selected_attributes.csv` |
| Basin-level copula GOF records | 456 | `03_results/step07-gof/copula_gof_all_basins.csv` |

## 5. Key findings so far

- **[Preliminary]** The saved Step 2 workflow retains 152 of 1,688 candidate catchments. This is a computational selection result, not evidence that the method generalizes to excluded catchments — evidence: `03_results/step02-d2f/d2f_results.csv` and `d2f_suitable.csv`.
- **[Preliminary]** In the saved Step 7 output, the proportions adequate under both CvM and AD are 89.47% for Frank, 88.16% for Gumbel, and 27.63% for Clayton — evidence: `03_results/step07-gof/copula_gof_summary.csv`. These rates depend on the Step 7 event reconstruction settings.
- **[Uncertain]** Saved k-NN diagnostics outperform saved robust-regression diagnostics on their respective evaluation sets, but the evaluation is not yet a validated ungauged-basin test because held-out Kendall's tau is used and stage settings differ — evidence: `03_results/step04-robust-regression/`, `03_results/step05-knn/`, and `05_documents/wrr_review_report.md`.

| Finding | Value | Evidence |
|---|---|---|
| Suitable catchments | 152 / 1,688 | `03_results/step02-d2f/d2f_suitable.csv` |
| Frank adequate by both GOF tests | 136 / 152 (89.47%) | `03_results/step07-gof/copula_gof_summary.csv` |
| Gumbel adequate by both GOF tests | 134 / 152 (88.16%) | `03_results/step07-gof/copula_gof_summary.csv` |

## 6. Current session

**Objective:** Convert the project to the canonical Toolkit 3.0 folder structure, repair internal paths and configuration, inspect the WRR review material, and validate the reorganized project without rerunning the science.

**Outcome:** Completed

**Work completed:**

- Migrated 145 files into canonical data, script, result, figure, document, reference, and archive folders; 11 toolkit/root files were kept in place.
- Added `02_scripts/00_config.R` and `02_scripts/run_all.R`.
- Updated active R/Rmd scripts to use project-relative configuration and canonical output names.
- Repaired helper/runtime defects in the copula summary, attribute summary, and GOF notebooks, including undefined `counts`, incorrect summarytools calls, mismatched attribute names, and a stray undefined expression.
- Repaired Stage 1 `catnames` provenance and summary-output path, Stage 2 error-log path, and machine-specific acquisition/bibliography paths.
- Repaired the saved Step 1 identifier vector and Step 2 full/suitable CSV inconsistency; originals are archived under `07_archive/data-issues/` and actions are recorded in `00_project-info/data_repair_log.csv`.
- Promoted the latest submitted manuscript and supporting-information DOCX to active working files; older drafts are archived.
- Renamed figures, tables, manuscripts, literature, and archived submission files to lowercase snake_case.
- Created `05_documents/wrr_review_report.md` and a DOCX revision brief after reviewing the WRR submission and decision letter.
- Added `00_project-info/migration_manifest.csv` with old paths, new paths, actions, move-time SHA-256 values, and sizes.
- Added `00_project-info/integrity_manifest.csv` with current post-cleanup SHA-256 values.
- Generated and validated `index.html` from the canonical project records.
- Updated the workspace, README, figure register, status, run summary, and environment record.

**Checks performed:**

- Canonical path and required-file validation passed.
- Static R parse check passed for all active and archived R/Rmd files, plus the new config and entry point.
- `12_summarize_copulas.R` and `13_summarize_attributes.R` executed successfully and generated canonical outputs.
- CSV parse and expected row-count checks passed.
- `Rscript 02_scripts/run_all.R --from 2 --to 7 --check` completed using saved inputs.
- Workspace JSON and referenced notebook validation passed.
- Move-time checksums were verified for all migrated files; the intentional Step 1/Step 2 data repairs are separately archived and logged.
- No active script contains legacy `01_analysis`, `02_output`, or `03_writeup` paths or machine-specific dataset paths.
- Markdown table consistency and publication PNG/SVG stem pairing passed.

**Files changed:** See the latest entry in `RUN_SUMMARY.md` and `00_project-info/migration_manifest.csv`.

**Problems and warnings:**

- No scientific analysis was rerun during migration.
- Raw HYSETS files, licences, provenance, and a dependency lockfile remain absent or incomplete.
- Legacy Step 2 and Step 7 sources used different event definitions. The canonical config now aligns both to Q30/90 days, but saved-output provenance still requires a rerun.
- Step 6 recomputes earlier models rather than consuming Step 4/Step 5 outputs; saved Step 6 coverage remains incomplete.
- The hybrid k-NN target-tau requirement remains a methodological blocker.
- Figure provenance and visual quality checks remain incomplete; all figures are draft.
- The WRR manuscript was rejected and is not ready for resubmission.

## 7. Pending tasks

| Priority | Task | Dependency / reason | Status |
|---|---|---|---|
| High | Reframe the manuscript hypothesis and claims around drought severity versus transition duration | Required by WRR reviews | Pending |
| High | Rerun from the canonical Q30/90-day definition and run sensitivity analyses | Legacy sources differed and saved-output provenance is incomplete | Pending |
| High | Define a leakage-free method for ungauged-basin Kendall's tau or remove target tau from HkNN | Required for valid ungauged application | Pending |
| High | Redesign validation so eligibility and fitting are nested within spatial folds | Current screening limits generalizability | Pending |
| High | Add probabilistic calibration, sharpness, and proper scores | Current metrics are primarily deterministic | Pending |
| High | Demonstrate end-to-end prediction of observed transition timing or occurrence | Current study evaluates parameter prediction only | Pending |
| High | Reconcile manuscript counts, GOF percentages, coverage values, and k-NN validation settings with saved outputs | Submitted numbers and methods are inconsistent | Pending |
| Medium | Replace Step 6 recomputation with declared Step 4/Step 5 inputs | Required for one producer per result | Pending |
| Medium | Create `renv.lock` from a clean, reviewed R environment | Required for exact dependency reproduction | Pending |
| Medium | Trace and regenerate publication figures from named sources, then run F8 | Current sources/exports remain partly manual | Pending |
| Low | Regenerate `index.html` whenever project records change | Dashboard must reflect current records | Complete |
| High | Replay the logged OpenAlex queries in Scopus and Web of Science | Subscription login unavailable in this environment | Pending |
| High | Approve the leakage-free issue-time design in `05_documents/prior_art_search.md` §8 | Replaces the rejected retrospective transition-duration target | Pending |

## 8. Next action

Approve the revised hypothesis and event definition in `05_documents/wrr_review_report.md` before rerunning any scientific stage.

## 9. Decisions and limitations

| Date | Decision or limitation | Reason | Impact / required action |
|---|---|---|---|
| 2026-11-29 | Execute a full canonical migration | User explicitly authorized destructive-scale reorganization and confirmed a backup | Old-to-new paths are recorded in `00_project-info/migration_manifest.csv` |
| 2026-11-29 | Centralize paths and parameters in `02_scripts/00_config.R` | Toolkit R3 requires one authoritative configuration source | Stage scripts now read config instead of duplicating paths |
| 2026-11-29 | Align Step 2 and Step 7 to the submitted Q30/90-day definition in `00_config.R` | The legacy sources differed and the WRR manuscript describes Q30/90 days | Saved outputs must be rerun or provenance-verified before claims are finalized |
| 2026-11-29 | Archive the rejected submission and stale conceptual documents | They are superseded/historical, not current evidence | Current documents and references are separated from archive |
| 2026-11-29 | Retain duplicate S1/S2 tables in results and archived submission package | They serve different packaging purposes | Duplication is documented rather than silently removed |
| 2026-11-29 | Treat saved outputs as preliminary computational evidence | No end-to-end rerun or independent validation was performed | Claims require revision and new validation evidence |
| 2026-11-30 | Use OpenAlex + Crossref for the prior-art search because Scopus and WoS require institutional login | Both subscription databases redirected to single sign-on; no session available in this environment | Query strings are logged in `03_results/prior-art/search_log.csv` and must be replayed in Scopus/WoS before any “first” claim |
| 2026-11-30 | Reframe the contribution as leakage-free, issue-time prediction of D2F occurrence and timing with event-level validation | Prior art already covers D2F characterization, transition probability, copula regionalization, and DFAA prediction | Copulas and CARAVAN are no longer defensible novelty; see `05_documents/prior_art_search.md` |
| 2026-11-30 | Treat the 152-basin set as an outcome-selected upper bound, not an ungauged result | Eligibility depends on observed D2F pairs and significant Kendall's tau | New cohort must be defined independently of the response |
