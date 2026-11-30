# Figure Register

**Project:** Copula-Based Regionalization of Drought-to-Flood Transitions  
**Font / fallback:** Not centrally recorded; legacy scripts use R/ggplot defaults  
**Type scheme:** Not centrally configured  
**Target width:** Not centrally recorded; journal width to be confirmed  
**Standard:** Toolkit 3.0 (2026-11-28)

## Scope and status

This register inventories the 47 distinct generated figure stems under `04_figures/`. Document PDFs in `05_documents/` and `07_archive/` are not figures and are excluded. Paired PNG/SVG/PDF exports share one row when they represent the same figure.

All entries are `draft v001`. No figure was regenerated or visually inspected during the canonical folder migration, so no entry is marked `review` or `final`. Dates below are filesystem last-write dates, not proof of reproducibility or approval. Sizes are marked `not recorded` where they were not established from a source specification.

Figure stems now use canonical lowercase snake_case names. The old-to-new mapping and move-time checksums are recorded in `00_project-info/migration_manifest.csv`. Source uncertainty is recorded rather than guessed. The `fig_01_copula_contour.pdf` export is declared by the helper but was not present in the migrated assets, so the figure remains draft.

## Register

### Publication figures

| Fig | File stem | Type | Message | Source script / path | Input data | Size (mm) | Status / version | Updated |
|---|---|---|---|---|---|---|---|---|
| P01 | `fig_01_copula_contour` | data | Compare the density contours of the median fitted Clayton, Frank, and Gumbel copulas | `02_scripts/10_plot_copula_contours.R` | `03_results/step02-d2f/d2f_suitable.csv` | not recorded | draft v001 | 2026-04-06 |
| P02 | `fig_02_methodology_d2f` | conceptual | Summarize the drought-to-flood extraction and regionalization workflow | not recorded | not recorded | not recorded | draft v001 | 2026-03-21 |
| P03 | `fig_03_study_area` | map | Show the spatial distribution of candidate and selected HYSETS catchments | `02_scripts/11_plot_study_area.R` | `03_results/step02-d2f/d2f_results.csv`; `01_data/external/hysets_attributes_caravan.csv` | not recorded | draft v001 | 2026-03-23 |
| P04 | `fig_04_attribute_correlation` | data | Show correlation structure among the selected catchment attributes | `02_scripts/03_select_attributes.Rmd` and/or `02_scripts/13_summarize_attributes.R`; exact producer not recorded | `03_results/step03-attributes/selected_attributes.csv` | not recorded | draft v001 | 2026-03-04 |
| P05 | `fig_05_d2f_copula_summary` | data | Summarize D2F pair counts, dependence, and selected copula-family distribution | `02_scripts/12_summarize_copulas.R` | `03_results/step02-d2f/d2f_suitable.csv` | not recorded | draft v001 | 2026-04-04 |
| P06 | `fig_06_kendall_tau_vs_theta` | data | Compare observed Kendall's tau with fitted copula parameters and model predictions | Step 4/Step 5 tau-comparison chunks; exact producer not recorded | `03_results/step02-d2f/d2f_suitable.csv`; saved model/LOOCV outputs | not recorded | draft v001 | 2026-04-06 |
| P07 | `fig_07_robust_regression_performance` | data | Summarize robust-regression fit and diagnostic behavior | Step 4 diagnostic chunks; exact assembled producer not recorded | `03_results/step04-robust-regression/` | not recorded | draft v001 | 2026-04-05 |
| P08 | `fig_08_hybrid_knn_performance` | data | Summarize hybrid k-NN LOOCV fit and diagnostic behavior | Step 5 diagnostic chunks; exact assembled producer not recorded | `03_results/step05-knn/` | not recorded | draft v001 | 2026-04-05 |
| P09 | `fig_09_knn_hyperparameter_optimization` | data | Show k-NN hyperparameter optimization across neighbor count and spatial weight | Step 5 grid-search visualization chunks; exact assembled producer not recorded | `03_results/step05-knn/*_grid_search.csv` | not recorded | draft v001 | 2026-04-07 |
| P10 | `fig_10_loco_cv` | data | Compare spatial LOCO performance of robust regression and hybrid k-NN | Step 6 LOCO chunks; exact assembled producer not recorded | `03_results/step06-loco/` | not recorded | draft v001 | 2026-03-25 |

### Working and diagnostic figures

| Fig | File stem | Type | Message | Source script / path | Input data | Size (mm) | Status / version | Updated |
|---|---|---|---|---|---|---|---|---|
| W01 | `model_fit_clayton` | data | Legacy Clayton model-fit diagnostic | not recorded | not recorded | not recorded | draft v001 | 2026-03-22 |
| W02 | `model_fit_frank` | data | Legacy Frank model-fit diagnostic | not recorded | not recorded | not recorded | draft v001 | 2026-03-22 |
| W03 | `model_fit_gumbel` | data | Legacy Gumbel model-fit diagnostic | not recorded | not recorded | not recorded | draft v001 | 2026-03-22 |
| W04 | `clayton_diagnostics` | data | Clayton robust-regression diagnostics | `02_scripts/04c_robust_regression_clayton.Rmd` | `03_results/step02-d2f/d2f_suitable.csv`; `03_results/step03-attributes/selected_attributes.csv` | not recorded | draft v001 | 2026-03-07 |
| W05 | `gumbel_diagnostics` | data | Gumbel robust-regression diagnostics | `02_scripts/04a_robust_regression_gumbel.Rmd` | `03_results/step02-d2f/d2f_suitable.csv`; `03_results/step03-attributes/selected_attributes.csv` | not recorded | draft v001 | 2026-03-07 |
| W06 | `frank_diagnostics` | data | Frank robust-regression diagnostics | `02_scripts/04b_robust_regression_frank.Rmd` | `03_results/step02-d2f/d2f_suitable.csv`; `03_results/step03-attributes/selected_attributes.csv` | not recorded | draft v001 | 2026-03-07 |
| W07 | `frank_dependence` | data | Compare positive and negative Frank dependence groups | `02_scripts/05c_knn_frank.Rmd` | `03_results/step05-knn/frank_loocv.csv` | not recorded | draft v001 | 2026-03-10 |
| W08 | `clayton_distance_analysis` | data | Relate attribute/copula distances to Clayton k-NN absolute error | `02_scripts/05b_knn_clayton.Rmd` | `03_results/step05-knn/clayton_loocv.csv` | not recorded | draft v001 | 2026-04-04 |
| W09 | `frank_distance_analysis` | data | Relate attribute/copula distances to Frank k-NN absolute error | `02_scripts/05c_knn_frank.Rmd` | `03_results/step05-knn/frank_loocv.csv` | not recorded | draft v001 | 2026-03-10 |
| W10 | `gumbel_distance_analysis` | data | Relate attribute/copula distances to Gumbel k-NN absolute error | `02_scripts/05a_knn_gumbel.Rmd` | `03_results/step05-knn/gumbel_loocv.csv` | not recorded | draft v001 | 2026-03-10 |
| W11 | `clayton_hyperparameter_optimization` | data | Show Clayton k-NN grid-search performance and selected hyperparameters | `02_scripts/05b_knn_clayton.Rmd` | `03_results/step05-knn/clayton_grid_search.csv` | not recorded | draft v001 | 2026-04-04 |
| W12 | `frank_hyperparameter_optimization` | data | Show Frank k-NN grid-search performance and selected hyperparameters | `02_scripts/05c_knn_frank.Rmd` | `03_results/step05-knn/frank_grid_search.csv` | not recorded | draft v001 | 2026-03-10 |
| W13 | `gumbel_hyperparameter_optimization` | data | Show Gumbel k-NN grid-search performance and selected hyperparameters | `02_scripts/05a_knn_gumbel.Rmd` | `03_results/step05-knn/gumbel_grid_search.csv` | not recorded | draft v001 | 2026-03-10 |
| W14 | `clayton_knn_diagnostics` | data | Clayton k-NN LOOCV diagnostics | `02_scripts/05b_knn_clayton.Rmd` | `03_results/step05-knn/clayton_loocv.csv` | not recorded | draft v001 | 2026-04-04 |
| W15 | `frank_knn_diagnostics` | data | Frank k-NN LOOCV diagnostics | `02_scripts/05c_knn_frank.Rmd` | `03_results/step05-knn/frank_loocv.csv` | not recorded | draft v001 | 2026-03-22 |
| W16 | `gumbel_knn_diagnostics` | data | Gumbel k-NN LOOCV diagnostics | `02_scripts/05a_knn_gumbel.Rmd` | `03_results/step05-knn/gumbel_loocv.csv` | not recorded | draft v001 | 2026-03-22 |
| W17 | `clayton_kendall_vs_fit` | data | Compare Clayton theta, Kendall's tau, and k-NN predictions | `02_scripts/05b_knn_clayton.Rmd` | `03_results/step02-d2f/d2f_suitable.csv`; Clayton LOOCV results | not recorded | draft v001 | 2026-04-04 |
| W18 | `frank_kendall_vs_fit` | data | Compare Frank theta, Kendall's tau, and k-NN predictions | `02_scripts/05c_knn_frank.Rmd` | `03_results/step02-d2f/d2f_suitable.csv`; Frank LOOCV results | not recorded | draft v001 | 2026-03-10 |
| W19 | `gumbel_kendall_vs_fit` | data | Compare Gumbel theta, Kendall's tau, and k-NN predictions | `02_scripts/05a_knn_gumbel.Rmd` | `03_results/step02-d2f/d2f_suitable.csv`; Gumbel LOOCV results | not recorded | draft v001 | 2026-03-10 |
| W20 | `gumbel_cluster_map` | map | Show Gumbel LOCO spatial clusters | `02_scripts/06a_loco_gumbel.Rmd` | `03_results/step02-d2f/d2f_suitable.csv`; selected attributes; HYSETS coordinates | not recorded | draft v001 | 2026-04-03 |
| W21 | `gumbel_observed_vs_predicted` | data | Compare observed and predicted Gumbel theta under LOCO | `02_scripts/06a_loco_gumbel.Rmd` | Saved in-memory `all_predictions`; complete prediction CSV is absent | not recorded | draft v001 | 2026-04-02 |
| W22 | `gumbel_residuals` | data | Show Gumbel LOCO residual distributions by method | `02_scripts/06a_loco_gumbel.Rmd` | Saved in-memory `all_predictions`; complete prediction CSV is absent | not recorded | draft v001 | 2026-04-03 |
| W23 | `frank_cluster_rmse_map` | map | Map Frank LOCO RMSE by spatial cluster and method | `02_scripts/06c_loco_frank.Rmd` | `03_results/step06-loco/frank_all_predictions.csv` | not recorded | draft v001 | 2026-03-25 |
| W24 | `frank_interval_coverage` | data | Show Frank LOCO 90% interval coverage by method | `02_scripts/06c_loco_frank.Rmd` | `03_results/step06-loco/frank_all_predictions.csv` | not recorded | draft v001 | 2026-03-25 |
| W25 | `frank_error_metrics` | data | Compare Frank LOCO error metrics across clusters | `02_scripts/06c_loco_frank.Rmd` | `03_results/step06-loco/frank_cluster_metrics.csv` | not recorded | draft v001 | 2026-03-25 |
| W26 | `frank_cluster_map_legacy` | map | Legacy Frank spatial-cluster map | Exact producer not recorded; related to `02_scripts/06c_loco_frank.Rmd` / alternate Frank notebook | HYSETS coordinates and selected basins | not recorded | draft v001 | 2026-03-21 |
| W27 | `frank_observed_vs_predicted` | data | Compare observed and predicted Frank theta under LOCO | `02_scripts/06c_loco_frank.Rmd` | `03_results/step06-loco/frank_all_predictions.csv` | not recorded | draft v001 | 2026-03-25 |
| W28 | `frank_residuals` | data | Show Frank LOCO residual distributions by method | `02_scripts/06c_loco_frank.Rmd` | `03_results/step06-loco/frank_all_predictions.csv` | not recorded | draft v001 | 2026-03-25 |
| W29 | `frank_theta_scatter_no_outliers` | data | Legacy Frank theta sensitivity view excluding outliers | not recorded | `03_results/step06-loco/frank_looc_sensitivity.csv` is related but exact input is not recorded | not recorded | draft v001 | 2026-03-21 |
| W30 | `frank_theta_scatter_with_outliers` | data | Legacy Frank theta sensitivity view including outliers | not recorded | `03_results/step06-loco/frank_looc_sensitivity.csv` is related but exact input is not recorded | not recorded | draft v001 | 2026-03-21 |
| W31 | `copula_gof_adequacy` | data | Compare CvM, AD, and joint adequacy rates across copula families | `02_scripts/07_copula_gof.Rmd` | `03_results/step07-gof/copula_gof_summary.csv` | not recorded | draft v001 | 2026-03-29 |
| W32 | `copula_summary_boxplots` | data | Show distributions of D2F event and pair counts | `02_scripts/12_summarize_copulas.R` | `03_results/step02-d2f/d2f_suitable.csv` | not recorded | draft v001 | 2026-11-29 |
| W33 | `copula_pair_count_histogram` | data | Show the distribution of D2F pair counts across retained catchments | `02_scripts/12_summarize_copulas.R` | `03_results/step02-d2f/d2f_suitable.csv` | not recorded | draft v001 | 2026-11-29 |
| W34 | `copula_family_distribution` | data | Show counts of retained catchments by selected copula family | `02_scripts/12_summarize_copulas.R` | `03_results/step02-d2f/d2f_suitable.csv` | not recorded | draft v001 | 2026-11-29 |
| W35 | `copula_tau_by_family` | data | Show Kendall's tau values grouped by selected copula family | `02_scripts/12_summarize_copulas.R` | `03_results/step02-d2f/d2f_suitable.csv` | not recorded | draft v001 | 2026-11-29 |
| W36 | `attribute_correlation_heatmap` | data | Show correlations among the 29 selected catchment attributes | `02_scripts/13_summarize_attributes.R` | `03_results/step03-attributes/selected_attributes.csv` | not recorded | draft v001 | 2026-11-29 |
| W37 | `attribute_distributions` | data | Show distributions of five key catchment attributes | `02_scripts/13_summarize_attributes.R` | `03_results/step03-attributes/selected_attributes.csv` | not recorded | draft v001 | 2026-11-29 |

## Detail blocks for complex figures

### P01 — Copula contour comparison

- **Panels:** Clayton, Frank, and Gumbel density contours.
- **Encodings:** common `u`/`v` probability axes, contour level, family label, theta, and Kendall's tau.
- **Statistics / uncertainty:** Median fitted theta by selected family; no uncertainty band is shown.
- **Palette / classifications:** Legacy red contour style; accessibility review not performed.
- **Caption draft:** Median fitted copula densities for the three Archimedean families among retained catchments.
- **Publisher exception:** None recorded.
- **Final check:** Not performed.

### P02 — D2F methodology

- **Panels:** Workflow schematic; exact panel structure not recorded.
- **Encodings:** Boxes, arrows, and labels; source file not recorded.
- **Statistics / uncertainty:** None documented.
- **Palette / classifications:** Not recorded.
- **Caption draft:** Conceptual workflow from streamflow event extraction to copula regionalization and validation.
- **Publisher exception:** None recorded.
- **Final check:** Not performed; reproducible source must be recovered or recreated.

### P05 — D2F and copula summary

- **Panels:** Pair-count distributions, dependence summaries, and copula-family counts; exact assembly not recorded.
- **Encodings:** Box plots, histograms, and bars.
- **Statistics / uncertainty:** Descriptive summaries only; no uncertainty intervals documented.
- **Palette / classifications:** Family colors are hard-coded in the helper; colorblind safety not checked.
- **Caption draft:** Distribution of D2F observations and fitted copula families among retained catchments.
- **Publisher exception:** None recorded.
- **Final check:** Not performed.

### P07 / W04–W06 — Robust-regression diagnostics

- **Panels:** residuals vs fitted, normal Q–Q, scale–location, and observed vs predicted.
- **Encodings:** points, 1:1 or zero-reference lines, and LOESS smooths.
- **Statistics / uncertainty:** In-sample fit diagnostics; the figure does not establish out-of-sample predictive skill.
- **Palette / classifications:** Legacy base-R colors.
- **Caption draft:** Robust-regression diagnostics for the relevant copula parameter.
- **Publisher exception:** None recorded.
- **Final check:** Not performed.

### P08 / W14–W16 — Hybrid k-NN diagnostics

- **Panels:** residuals vs fitted, normal Q–Q, scale–location, and observed vs predicted LOOCV values.
- **Encodings:** points, 1:1 or zero-reference lines, and LOESS smooths.
- **Statistics / uncertainty:** LOOCV point predictions and neighbor-based standard errors; calibration of intervals is not shown in these panels.
- **Palette / classifications:** Legacy base-R colors.
- **Caption draft:** Hybrid k-NN LOOCV diagnostics for the relevant copula parameter.
- **Publisher exception:** None recorded.
- **Final check:** Not performed; target-tau leakage concern remains open.

### P09 / W11–W13 — Hyperparameter optimization

- **Panels:** R² heatmap, RMSE heatmap, R² vs `k`, and R² vs `alpha`.
- **Encodings:** tile color, line color, and marked optimum.
- **Statistics / uncertainty:** LOOCV point estimates over the search grid; no uncertainty surface is shown.
- **Palette / classifications:** Viridis/plasma/turbo in legacy code; final assembled export not inspected.
- **Caption draft:** k-NN LOOCV performance across neighbor count and spatial/coupla weighting.
- **Publisher exception:** None recorded.
- **Final check:** Not performed.

### P10 / W20–W28 — LOCO validation

- **Panels:** cluster map, observed vs predicted, residuals, cluster RMSE, error metrics, and interval coverage; exact publication assembly not recorded.
- **Encodings:** map fill, points, box plots, and coverage bars.
- **Statistics / uncertainty:** RMSE, MAE, R², bias, and empirical 90% interval coverage; evaluated basin counts differ by family/method.
- **Palette / classifications:** Legacy method colors and Viridis map scales.
- **Caption draft:** Spatial LOCO performance of robust regression and hybrid k-NN for the relevant copula parameter.
- **Publisher exception:** None recorded.
- **Final check:** Not performed; missing prediction tables and incomplete Step 6 coverage must be resolved.

## F8 final quality gate

- [ ] Source script/path and input files are recorded and reproduce every figure.
- [ ] Message, panels, encodings, statistics, and caption agree.
- [ ] Typography passes F3.
- [ ] Accessibility and final-page design pass F4.
- [ ] Scientific content passes F5.
- [ ] Nothing is clipped, overlapping, or changed outside the requested edit.
- [ ] Dimensions and export pass F6; files were inspected at 100%.
- [ ] `FIGURES.md` and `RUN_SUMMARY.md` are current after figure-specific checks.

**Current gate result:** Not performed. All figures remain draft.
