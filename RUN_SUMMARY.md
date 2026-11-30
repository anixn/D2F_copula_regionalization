# Run Summary

**Project:** Copula-Based Regionalization of Drought-to-Flood Transitions  
**Last updated:** 2026-11-30 09:05

## Entries

<!-- Newest run first. Keep failed and partial runs. -->

## 2026-11-30 09:05 — Prior-art search and novelty assessment

**Command:**

```powershell
python 02_scripts/14_prior_art_search.py
python 02_scripts/15_build_reference_shortlist.py
python 02_scripts/16_render_reference_table.py
pandoc 05_documents/prior_art_search.md -o 05_documents/prior_art_search.docx --toc --toc-depth=2
python 02_scripts/17_finalize_prior_art_docx.py
```

**Result:** Completed, with one access limitation

**Inputs / configuration:**

- 42 title/abstract queries in 7 categories (D2F, copula, PUB, early warning, validation, data), each run in relevance and citation order for 2000–2026.
- OpenAlex as the open index; Crossref for DOI verification.
- Scopus and Web of Science were opened in the in-app browser but both require institutional single sign-on.

**Outputs changed:**

- `05_documents/prior_art_search.md` and `05_documents/prior_art_search.docx` (landscape, TOC, 25 tables).
- `03_results/prior-art/search_log.csv`, `prior_art_records.csv` (3,581 unique), `prior_art_core.csv` (1,850 screened).
- `03_results/prior-art/key_references.csv` (42/42 DOIs resolved) and `reference_table.md`.
- New scripts `16_render_reference_table.py` and `17_finalize_prior_art_docx.py`; `15_build_reference_shortlist.py` now caches resolved rows.
- Updated `README.md` and `PROJECT_STATUS.md`.

**Checks:**

- 84 retrievals issued; 81 successful; 3 API rate-limit failures documented in the search log.
- De-duplication reduced 6,907 records to 3,581; title/abstract screening retained 1,850.
- All 42 curated references resolved against Crossref; one incorrect DOI (`10.1111/2041-210X.13612`) was replaced with `10.1111/2041-210X.13650` (Meyer & Pebesma 2021).
- A previously cited "Stock et al. (2025), Spatial cross-validation for hydrological regionalization, WRR, in review" could not be verified and is flagged as unusable; the verified paper is Stock (2025), Frontiers in Remote Sensing.

**Key results:**

- D2F characterization, transition probability, copula regionalization, and DFAA prediction are all already published (2022–2026). Copulas and CARAVAN are no longer defensible novelty.
- Closest competitor: Anderson et al. (2026, ERL, `10.1088/1748-9326/ae6d19`), conditional transition probability in 4,299 European catchments, without ungauged regionalization.
- Remaining white space: leakage-free, issue-time prediction of D2F occurrence and timing, with streamflow confined to labels and event-level probabilistic validation under nested spatial CV.
- The 152-basin suitable set is outcome-selected and uses target Kendall's tau; it is an upper bound, not an ungauged result.

**Warnings / incomplete work:**

- No Scopus or Web of Science result counts; the exact query strings are logged for replay after login.
- OpenAlex under-covers Chinese-language and conference literature.
- No scientific rerun; no new model was fitted.

**Next action:** Approve the issue-time, leakage-free design in `05_documents/prior_art_search.md` §8, then download HYSETS daily forcing and rebuild the cohort independently of D2F outcomes.


## 2026-11-29 22:42 — Dashboard generation and independent audit

**Command:**

```powershell
python 00_project-info/standards/update_dashboard.py --root .
Rscript C:\Users\deshm\AppData\Local\Temp\opencode\validate_d2f_organization.R
python C:\Users\deshm\AppData\Local\Temp\opencode\validate_d2f_canonical.py
python C:\Users\deshm\AppData\Local\Temp\opencode\verify_d2f_moves.py
Rscript 02_scripts/run_all.R --from 2 --to 7 --check
python C:\Users\deshm\AppData\Local\Temp\opencode\validate_d2f_dashboard.py
python C:\Users\deshm\AppData\Local\Temp\opencode\verify_integrity_manifest.py
```

**Result:** Completed

**Inputs / configuration:**

- Existing canonical records, data/results/figures, and toolkit dashboard generator.
- Pre-cleanup and current integrity manifests.

**Outputs changed:**

- Generated `index.html` at the project root.
- Updated `README.md`, `PROJECT_STATUS.md`, and this run summary to record dashboard availability and validation.
- Updated `00_project-info/integrity_manifest.csv` after the final audit.

**Checks:**

- Canonical layout and required-file validation passed.
- All 21 active/archived R/Rmd scripts passed static parsing.
- CSV parsing, row counts, Step 1/Step 2 consistency, workspace JSON, and publication figure pairs passed.
- Moved scientific assets retained their pre-migration hashes; three repaired files retained verified archived originals.
- Stage 2–7 check-only run completed; Stage 6 correctly reports 5/12 declared outputs present.
- Browser inspection reported no console errors, no horizontal overflow, and expected dashboard sections.
- `index.html` contains no placeholders or external resources.
- Dashboard file links in the rendered DOM exist (15 links checked).
- Integrity manifest matched current hashes before the final post-entry regeneration.

**Key results:**

- The project remains in the canonical layout with no legacy folders.
- `index.html` is generated from project records and is self-contained.
- No new scientific analysis was run.

**Warnings / incomplete work:**

- The dashboard reflects current documentation only; it does not imply scientific validation.
- Stage 6 remains incomplete pending scientific revision.

**Next action:** Regenerate `index.html` after the next approved status/run update.

## 2026-11-29 17:55 — Full canonical Toolkit 3.0 migration and WRR review

**Command:**

```powershell
python C:\Users\deshm\AppData\Local\Temp\opencode\migrate_d2f_canonical.py --dry-run
python C:\Users\deshm\AppData\Local\Temp\opencode\migrate_d2f_canonical.py
python C:\Users\deshm\AppData\Local\Temp\opencode\repair_step2_outputs.py
Rscript C:\Users\deshm\AppData\Local\Temp\opencode\repair_step1_ids.R
Rscript C:\Users\deshm\AppData\Local\Temp\opencode\validate_step1_ids.R
Rscript C:\Users\deshm\AppData\Local\Temp\opencode\convert_wrr_report.R
Rscript C:\Users\deshm\AppData\Local\Temp\opencode\validate_d2f_organization.R
Rscript 02_scripts/12_summarize_copulas.R
Rscript 02_scripts/13_summarize_attributes.R
Rscript 02_scripts/run_all.R --from 2 --to 7 --check
python C:\Users\deshm\AppData\Local\Temp\opencode\validate_d2f_canonical.py
python C:\Users\deshm\AppData\Local\Temp\opencode\verify_d2f_moves.py
python C:\Users\deshm\AppData\Local\Temp\opencode\create_integrity_manifest.py
python -m json.tool d2f_copula.code-workspace
```

**Result:** Completed

**Inputs / configuration:**

- 156 pre-migration files and the pre-migration SHA-256 manifest.
- Research Workflow Toolkit 3.0.
- WRR submission snapshot, decision letter, manuscript, active scripts, saved data/results/figures, and references.
- User authorization for a full canonical reorganization with an existing backup.

**Outputs changed:**

- Moved/renamed 145 files into `01_data/`, `02_scripts/`, `03_results/`, `04_figures/`, `05_documents/`, `06_references/`, and `07_archive/`; 11 toolkit/root files stayed in place.
- Added `00_project-info/migration_manifest.csv`, `00_project-info/integrity_manifest.csv`, `02_scripts/00_config.R`, and `02_scripts/run_all.R`.
- Updated active R/Rmd scripts to use configuration-based project-relative paths and canonical output names.
- Repaired Stage 1 `catnames` provenance and summary output, Step 2 error-log output, and machine-specific acquisition/bibliography paths.
- Repaired the saved Step 1 identifier vector and Step 2 full/suitable CSV inconsistency; originals are archived under `07_archive/data-issues/` and logged in `00_project-info/data_repair_log.csv`.
- Aligned Step 2 and Step 7 configuration to the submitted Q30/90-day definition and `p_tau < 0.15`.
- Promoted the latest submitted manuscript and supplement to active working files and archived the older drafts.
- Renamed the workspace to `d2f_copula.code-workspace` and updated its notebook reference.
- Rewrote `README.md`, `PROJECT_STATUS.md`, `FIGURES.md`, and this run summary for the canonical layout.
- Created `05_documents/wrr_review_report.md` and `wrr_review_report.docx` after reviewing the WRR submission and decision letter.
- Archived the rejected submission and stale conceptual documents; retained duplicate S1/S2 tables in results and archive for packaging integrity.

**Checks:**

- Migration dry run accounted for all 156 files before any move.
- Move-time SHA-256 verification passed for every moved file.
- Post-migration asset verification passed for unchanged data, results, figures, literature, and archive files; intentionally repaired files have verified archived originals.
- Step 2 consistency checks passed: 152 included rows and 152 selected-family theta values.
- Step 1 identifier checks passed: 1,688 repaired `catnames` values normalize to the matrix columns and the streamflow matrix is unchanged.
- Static R parsing passed for all R/Rmd files, including archived notebooks and the new config/entry point.
- `12_summarize_copulas.R` and `13_summarize_attributes.R` executed successfully after runtime repairs and wrote canonical working figures/tables.
- CSV parsing and expected row counts passed.
- `run_all.R --from 2 --to 7 --check` completed from saved inputs without executing analyses; Stage 6 reported 5/12 declared outputs present, making the remaining validation gap explicit.
- Canonical required-file, path-hygiene, snake_case, workspace, figure-pair, and Markdown-table checks passed.
- No active script contains legacy folder roots or machine-specific dataset paths.
- **Not performed:** full scientific rerun, figure regeneration/visual QC, provenance/licence audit, or `renv.lock` creation.

**Key results:**

- The project now follows the canonical Toolkit 3.0 structure with one configuration source and one stage entry point.
- All 1,688/152-basin datasets, model outputs, figures, and archived submission assets remain present; moved scientific assets retain their pre-migration hashes.
- The WRR review material is summarized in `05_documents/wrr_review_report.md` with a prioritized revision sequence.
- Scientific blockers remain explicit: unverified legacy run provenance, target-tau leakage, partial Step 6 outputs, differing Step 5/Step 6 k-NN methods, and unsupported operational claims.

**Warnings / incomplete work:**

- The migration changed organization and paths, not scientific results.
- Legacy Step 2 and Step 7 sources used different event settings; `00_config.R` now aligns both to Q30/90 days, but saved outputs still require a provenance-verifying rerun.
- The first Step 2 repair validation halted on an overly strict single-theta-column check; validation was corrected to check each row's selected copula family and the idempotent repair rerun passed.
- Helper-script runs emitted nonfatal warnings that some installed packages were built under R 4.4.3 while the session runs R 4.4.1.
- Full pipeline execution has not been validated end to end.
- All figures remain draft until reproducible sources and F8 checks are complete.

**Next action:** Approve the revised hypothesis and event definition in `05_documents/wrr_review_report.md` before rerunning any scientific stage.

## Historical entries (pre-canonical layout)

The paths below are historical and no longer describe the current folder structure.

## 2026-11-29 16:56 — Nondisruptive project organization and integrity checks

**Command:**

```powershell
Rscript C:\Users\deshm\AppData\Local\Temp\opencode\validate_d2f_organization.R
python C:\Users\deshm\AppData\Local\Temp\opencode\validate_d2f_organization.py
python -m json.tool 202601_RG_Copula.code-workspace
python 00_project-info\standards\update_dashboard.py --help
```

The checksum comparison used the pre-organization manifest `C:\Users\deshm\AppData\Local\Temp\opencode\d2f_before_organization.csv` and the following logic:

```powershell
$before = Import-Csv -LiteralPath 'C:\Users\deshm\AppData\Local\Temp\opencode\d2f_before_organization.csv'
# For each original path, compare SHA-256 with the current file.
# Map Frank_LOOC.csv to 02_output\Step6_output\frank_looc.csv before comparison.
```

The result-file move was executed only after verifying its expected checksum and confirming that the destination did not exist:

```powershell
Move-Item -LiteralPath 'Frank_LOOC.csv' -Destination '02_output\Step6_output\frank_looc.csv'
```

**Result:** Completed

**Inputs / configuration:**

- 151 pre-existing project files.
- Research Workflow Toolkit 3.0 in `00_project-info/standards/`.
- Existing R notebooks, helper scripts, CSV/RData outputs, figures, and writeup files.
- No scientific configuration was changed; no analysis seed or model parameter was changed.

**Outputs changed:**

- Added `README.md`, `PROJECT_STATUS.md`, `RUN_SUMMARY.md`, `FIGURES.md`, and `session_info.txt`.
- Moved `Frank_LOOC.csv` to `02_output/Step6_output/frank_looc.csv`; size 3,711 bytes and SHA-256 `26237E6C851712E5F69E9660CD92E196A5F699AA39C1AFDE8635BE0A9FBDCB68` are unchanged.
- Repaired `202601_RG_Copula.code-workspace`: removed trailing commas and replaced the stale `Step04b_Tech2_HybridSimilarity.rmd` reference with `Step04b_LogReg_Frank.rmd`.
- No scientific data, model object, table, figure, or manuscript was edited.

**Checks:**

- **R syntax:** 14 R Markdown files and 5 R scripts parsed successfully; 19 passed, 0 failed.
- **CSV integrity:** 34 CSV files parsed and matched expected data-row counts.
- **RData structure:** `Step01_q_1688_qdf.RData` contains 1,688 catchment columns and 13,149 daily dates.
- **Workspace:** strict JSON parsing passed; the referenced notebook exists.
- **Checksums:** 149 original files unchanged at their original paths; one moved with an identical checksum; only the workspace file changed; zero original files missing.
- **Duplicates:** `Tables_S1.xlsx` and `Tables_S2.xlsx` each have a byte-identical copy under `03_writeup/Submission01/`; both copies retained intentionally.
- **Dashboard tooling:** `update_dashboard.py --help` executed successfully; no dashboard was generated. The safe project-root invocation is documented in `README.md`.
- **Dependency audit:** no `source()` calls were found; stage dependencies are file-based and root-relative. Acquisition/export path defects, stale conceptual documents, and machine-specific bibliography paths were recorded rather than changed.
- **Not performed:** end-to-end analysis rerun, figure regeneration, visual figure inspection, provenance/licence audit, and dependency-lock creation.

**Key results:**

- The established project layout remains intact and is mapped to Toolkit 3.0 in `README.md`.
- The project now has the required README, status, run, figure, and environment records.
- The figure register inventories 41 distinct generated figure stems; all remain draft pending source and F8 checks.
- Scientific blockers are recorded in `PROJECT_STATUS.md`, including inconsistent Step 2/Step 7 event definitions, incomplete Step 6 outputs, and unresolved target-tau availability.

**Warnings / incomplete work:**

- This was an organization and static-integrity pass, not a computational or scientific validation.
- Legacy absolute paths, missing raw-data provenance, absent central configuration/entry point, and missing `renv.lock` remain.
- Figure source/export mismatches and missing prediction tables remain unresolved.
- One final PowerShell summary command failed because of shell syntax; it changed no files and was rerun successfully.

**Next action:** Review `03_writeup/decision_letter_wrr.md` and reconcile the Step 2/Step 7 event definitions before any scientific stage is rerun.

## 2026-11-29 (time not recorded) — Initial configuration checks

**Command:**

```powershell
python -m json.tool 202601_RG_Copula.code-workspace > $null
python C:\Users\deshm\AppData\Local\Temp\opencode\validate_d2f_organization.py
```

**Result:** Partly completed

**Inputs / configuration:** Existing workspace file and planned CSV validator.

**Outputs changed:** None.

**Checks:**

- R syntax extraction/parsing passed for all 19 R/Rmd files.
- Strict workspace JSON parsing failed because the legacy workspace contained trailing commas.
- The CSV validator command failed because the validator script had not yet been created.

**Key results:** The checks identified a workspace-format issue before any scientific files were touched.

**Warnings / incomplete work:** Workspace repair and CSV validator creation were still required.

**Next action:** Repair the workspace JSON, create the CSV validator, and rerun the checks. This was completed in the entry above.
