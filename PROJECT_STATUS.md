# Project Status

**Last updated:** 2026-11-30 17:19  
**Subtitle:** Issue-time prediction and validated transfer of drought-to-flood dependence in pseudo-ungauged catchments  
**Overall status:** In progress  
**Current stage:** Acquire  
**Last working session:** 20261130

## 1. What is this study about?

- **Project summary:** The project is being revised from retrospective copula-parameter regionalization to a leakage-free test of whether drought-to-flood dependence adds target-available probabilistic information about subsequent hydrological flood onset. The authoritative revision protocol is `05_documents/wrr_revision_design.md`; it defines exactly three objectives, the data contract, model ladder, validation, and acceptance gates. No revised scientific model has yet been fitted.
- **Research question:** Does retrospective drought-to-flood dependence add calibrated, out-of-sample issue-time prediction skill in pseudo-ungauged catchments beyond catchment attributes, antecedent meteorological state, seasonality, and direct probabilistic baselines, and over what spatial, temporal, and hydroclimatic domain does any added skill transfer?

## 2. Research objectives

1. **Leakage-free prediction problem:** Estimate calibrated issue-time probabilities of flood onset and timing during accessible drought using a response-independent cohort/schedule, pseudo-ungauged predictors, causal donor histories, and explicit censoring.
2. **Incremental dependence value:** Test whether regionalized D2F dependence improves 30-day Brier and 90-day integrated Brier performance over a matched direct model, and separately quantify target, temporal, spatial-validation, and selection optimism.
3. **Domain of transfer:** Determine the calibration, uncertainty, and hydroclimatic domain of any dependence-related value under nested spatial-block rolling-origin validation and an untouched non-overlapping external catchment sample.

## 3. Overall project status

| Stage | Status | Evidence |
|---|---|---|
| Research design | In progress | `05_documents/wrr_revision_design.md` contains the consolidated three-objective protocol and acceptance gates; approval and executable freeze remain pending |
| Data acquisition and preparation | In progress | Full source inventory and coverage audit completed; CRS, licences, regulation metadata, and attribute provenance remain open |
| Analysis and modelling | Blocked | Legacy Step 4/5 outputs use response-selected catchments and target tau; no revised issue-time model has been fitted |
| Validation and uncertainty | Blocked | Nested spatial-block rolling-origin folds, causal donor histories, censoring-aware scores, and external de-duplication are designed but not implemented |
| Figures, tables, and manuscript | Blocked | Active WRR manuscript/review files are absent; legacy submission-era products require replacement after revised validation |

| Evidence area | State |
|---|---|
| Computational work | Legacy outputs only; not independently reproduced and not valid evidence for the revised estimand |
| Scientific validation | Not assessed; no revised outer-fold or external predictions exist |
| Interpretation and documentation | In progress; prior-art evidence, proposed protocol, and local source assessment documented |

## 4. Project metrics

| Metric | Value | Source |
|---|---|---|
| Revised research objectives | 3 | `05_documents/wrr_revision_design.md` §3 |
| Local HYSETS daily files | 12,162 | `D:/Datasets/Caravan_2025/timeseries/hysets/`; not yet an eligible cohort |
| Revised co-primary metrics | 30-day Brier + 90-day integrated Brier | `05_documents/wrr_revision_design.md` §9 |
| Revised validation predictions | 0 | No revised issue-time model or outer-fold prediction files exist |

## 5. Key findings so far

- **[Prior-art finding]** Copula regionalization and D2F probability/prediction are already published; the defensible contribution is incremental issue-time value, leakage quantification, and validated transfer — evidence: `05_documents/prior_art_scopus_wos_validation.md`.
- **[Design finding]** The legacy 152-catchment cohort is response-selected and cannot estimate occurrence or pseudo-ungauged performance — evidence: `02_scripts/02_diagnose_d2f.Rmd` and `03_results/step02-d2f/d2f_suitable.csv`.
- **[Preliminary limitation]** The legacy hybrid k-NN requires held-out target tau, creating target leakage — evidence: `02_scripts/05a_knn_gumbel.Rmd`, `05b_knn_clayton.Rmd`, `05c_knn_frank.Rmd` and `06a_loco_gumbel.Rmd`.
- **[Data finding]** The completed audit confirms 12,162 HYSETS files, 216 combined attribute columns, and 12,162 matching valid boundary polygons. CAMELS is not a clean external set: 641 station numbers overlap HYSETS and the one coordinate match is the same catchment, leaving 30 CAMELS catchments after exact screening.
- **[Validation status]** No revised issue-time predictions exist; historical copula GOF rates and parameter errors are not evidence of flood-onset forecast skill.

| Finding | Value | Evidence |
|---|---|---|
| Revised objectives | Exactly 3 | `05_documents/wrr_revision_design.md` §3 |
| Local HYSETS daily files | 12,162 | `D:/Datasets/Caravan_2025/timeseries/hysets/`; source inventory, not an eligible cohort |
| Local HYSETS variables | 42 per file | `03_results/data-audit/README.md`; streamflow plus forcing and four soil layers |
| Legacy response-selected set | 152 / 1,688 | `03_results/step02-d2f/d2f_suitable.csv`; diagnostic only |

## 6. Current session

**Objective:** Inspect the user-identified local Caravan/HYSETS source tree and map it to the revised data requirements.

**Outcome:** Completed for source inventory, coverage, variable QC, boundary, and overlap audits; scientific cohort construction remains pending.

**Work completed:**

- Inspected `D:/Datasets/Caravan_2025/`, including HYSETS time series, attributes, boundaries, code/metadata, and six non-HYSETS source groups.
- Confirmed 12,162 HYSETS CSV files with 42 columns each, combining streamflow with precipitation, temperature, PET, SWE, radiation, pressure, wind, dewpoint, and four ERA5-Land soil-moisture layers.
- Established variable units and local-time processing from the Caravan code and documented them in `03_results/data-audit/README.md` and `05_documents/local_data_assessment.md`.
- Added read-only audit scripts `02_scripts/21_audit_caravan_sources.R` and `02_scripts/22_check_caravan_variables.R`.
- Updated the README data inventory, revised-design data table, and current status to use the local source tree rather than the absent historical processed matrix.
- Created `05_documents/protocol-review/` with a plain-language summary, full protocol, seven Pele flowcharts, and an approval checklist.
- Added `02_scripts/23_build_pele_flowcharts.py`, which generates the flowchart pages and direct playground links.

**Checks performed:**

- Confirmed the HYSETS source contains 12,162 files and that the final file (`hysets_9011.csv`) shares the 42-column schema.
- Confirmed HYSETS attributes contain 12,162 rows across Caravan, HydroATLAS, and gauge metadata tables.
- Confirmed the local HYSETS shapefile lacks a `.prj`, so CRS-dependent buffers cannot yet be computed.
- Confirmed the three HYSETS attribute tables have no explicit regulation field.
- R parse checks passed for both new audit scripts. Early failures involved unattached `data.table`, raw MD5 conversion, variable/unit recycling, and resume-mode handling. Each was corrected and logged; the verified 12,162-row coverage checkpoint is reused for the remaining audit.
- Full inventory, attribute joins, shapefile checks, overlap counts, and external-source inventory completed; no event extraction or model fitting was performed.
- The dashboard summary parser was corrected so the status summary is not concatenated with the research question.

**Files changed:** See the latest entry in `RUN_SUMMARY.md`.

**Problems and warnings:**

- The source audit is not a revised cohort and does not establish event prevalence or transferable skill.
- Dataset-specific licences remain unverified; the local BSD-3-Clause licence applies to code.
- CRS, regulation metadata, streamflow-derived attribute provenance, external overlap, and reanalysis latency remain unresolved.
- The historical 1,688-catchment matrix and active WRR manuscript/review files remain absent from the project tree.

## 7. Pending tasks

| Priority | Task | Dependency / reason | Status |
|---|---|---|---|
| High | Complete the 12,162-file HYSETS coverage/schema/missingness audit and 24-file variable QC | Clean run and full-coverage assertions passed; outputs under `03_results/data-audit/` | Complete |
| High | Review and approve the protocol package in `05_documents/protocol-review/` | Blocks implementation; use `review_checklist.md` | Pending |
| High | Resolve the HYSETS shapefile CRS | `.prj` is absent; metric buffers/blocks are blocked | Pending |
| High | Obtain dataset-specific licences and original source metadata | The local BSD licence applies to code, not necessarily data | Pending |
| High | Acquire regulation/reservoir indicators or restrict the study domain | No explicit regulation field exists in the three local HYSETS attribute tables | Pending |
| High | Audit HydroATLAS and other static attributes for streamflow-derived quantities | Runoff/baseflow signatures can leak target information | Pending |
| High | Build the response-independent cohort and one-index-issue-per-episode table from local per-gauge files | Use all eligible catchments, including zero-flood episodes | Pending |
| High | Implement discrete-time survival labels with complete 90-day follow-up and explicit `>90` category | Legacy missing-as-false and ordinal prewhitening logic are invalid for revised labels | Pending |
| High | Freeze geographic/hydrologic blocks, buffers, rolling origins, causal donor cutoffs, and purge/embargo rules | Requires verified coverage and CRS | Pending |
| High | Implement matched M0–M6 models with fold-local preprocessing/calibration and identical test cases | Needed to identify incremental dependence value | Pending |
| High | Harmonize and de-duplicate non-HYSETS external cohorts | 642 minimum HYSETS/CAMELS overlaps found; only 30 CAMELS catchments remain after exact screening, so other external groups are needed | Pending |
| High | Restore the active WRR manuscript, decision letter, and review report | Referenced historically but absent from the current working tree | Blocked |
| Medium | Create `renv.lock` and one revised pipeline entry point after methods are approved | Legacy entry point only covers Stages 1–7 | Pending |
| Medium | Regenerate publication figures/tables from revised saved predictions and pass F8 | Legacy figures remain submission-era drafts | Pending |
| High | Refresh Scopus/WoS surgical searches and verify closest-competitor full texts before submission | Novelty must be checked against fast-moving 2026 literature | Pending |

## 8. Next action

Review `05_documents/protocol-review/README.md` and `review_checklist.md`; approve or change the open decisions. Implementation starts only after the checklist is signed off.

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
| 2026-11-30 | Use subscription-verified prior art to reframe the contribution around incremental forecast value and leakage inflation | D2F probability, antecedent predictors, copula early warning, and DFAA ML forecasting are already published | Primary objective and validation gates are in `05_documents/prior_art_scopus_wos_validation.md` |
| 2026-11-30 | Consolidate the revised study in `05_documents/wrr_revision_design.md` with exactly three objectives | User requested crisp objectives, data requirements, and a solid WRR validation study | Protocol is proposed, not executed; approval and configuration freeze remain pending |
| 2026-11-30 | Make nested spatial-block rolling-origin validation primary and require donor outcomes complete before the issue time | Spatial CV alone can use future donor labels and overstate issue-time skill | All revised fits must enforce causal donor histories, 90-day purge, and episode embargo |
| 2026-11-30 | Define the primary endpoint as flood onset during or following forcing-defined drought | A literal drought-end-to-flood endpoint is unobserved at issue time and needs a second event time | Manuscript must not conflate conditional flood hazard with retrospective hydrological D2F duration |
| 2026-11-30 | Use 30-day Brier and 90-day integrated Brier as co-primary metrics; treat CRPS as related secondary evidence | For fully observed event times CRPS and integrated Brier are algebraically related | Avoid presenting them as independent confirmation; use simultaneous paired uncertainty for the two Brier endpoints |
| 2026-11-30 | Separate target-response, temporal, spatial-validation, and outcome-selection optimism | The observed-target-tau model difference alone confounds leakage with estimator noise/shrinkage and architecture | Run matched ablations and do not label M7 a guaranteed upper bound |
| 2026-11-30 | Use `D:/Datasets/Caravan_2025/` as the primary local source for revised data preparation | User identified the source tree; it contains 12,162 HYSETS files with streamflow and forcing plus attributes, boundaries, and external source groups | Replace reliance on the absent 1,688-catchment matrix; complete source audit, CRS/licence/regulation/provenance checks, and build a new response-independent cohort |
