# Scopus/Web of Science Prior Art and a Validation-Centric Revision

**Project:** Drought-to-flood (D2F) transition prediction and copula regionalization  
**Search date:** 2026-11-30  
**Subscription access:** Institutional IP access succeeded. Scopus was accessible directly; Web of Science identified **Pandit Deendayal Petroleum University**.  
**Status:** Structured prior-art search and study-design recommendation; not a PRISMA systematic review.  
**Superseding design:** `05_documents/wrr_revision_design.md` now contains the consolidated three-objective protocol, data contract, validation plan, and WRR evidence package. Where this memo and the revised design differ, use the revised design.

---

## 1. Executive verdict

The original framing — *copula-based regionalization of drought-to-flood transitions* — is not novel enough. The subscription search confirms and strengthens the earlier OpenAlex conclusion:

- D2F characterization is mature.
- Conditional D2F probability is already published.
- Antecedent drought development as a predictor of subsequent extreme precipitation is already published.
- Meteorological-to-hydrological D2F propagation across 1,034 catchments is already published.
- Copula-based D2F frequency/risk analysis is established.
- Copula plus machine-learning early warning is already published.
- Probabilistic and subseasonal D2F forecasting already exists.
- Copula-based ungauged prediction exists, but for streamflow rather than D2F onset.

The defensible contribution is therefore **not** a new copula, a new D2F index, or a new ML model. It is a test of whether retrospective D2F dependence adds transferable, target-available forecast skill in pseudo-ungauged catchments, and a leakage-audited validation framework that measures that skill at the decision time.

> **Recommended primary objective:** Determine whether retrospective drought–flood dependence contains transferable information for predicting the probability and timing of hydrological flood onset in pseudo-ungauged catchments, beyond catchment attributes, antecedent meteorological state, seasonality, and persistence baselines; quantify leakage inflation and the hydroclimatic domain over which transfer works.

This objective is scientifically testable and remains publishable if the answer is “the copula adds no skill,” because the paper would then resolve an operational question rather than merely introduce another framework.

---

## 2. Search protocol

### 2.1 Databases and fields

| Database | Interface | Field | Coverage |
|---|---|---|---|
| Scopus | Institutional IP web session and document-search endpoint | `TITLE-ABS-KEY` | 2000–2026; primary documents |
| Web of Science Core Collection | Institutional IP advanced search | `TS=` | 2000–2026; all indexed document types |

No language or document-type filters were applied. Scopus and WoS field semantics differ: WoS `TS` includes Keywords Plus, whereas Scopus `TITLE-ABS-KEY` is closer to title/abstract/keywords. Counts are therefore comparable by concept, not expected to match exactly.

### 2.2 Retrieval strategy

- **18 broad concept queries** covering D2F prediction, DFAA prediction, copulas, PUB, HYSETS/Caravan/CAMELS, leakage, spatial validation, proper scores, hazard forecasting, and survival prediction.
- Scopus: top 200 by relevance plus top 100 by citation count for each query.
- WoS: all records for each query; the largest retained query had 125 records after Q14 was refined.
- **Five surgical queries** tested the exact novelty boundary: D2F + ungauged, D2F + regionalization, D2F + copula, D2F prediction + validation/scoring, and D2F + attributes/leakage/spatial validation.
- DOI/title de-duplication across databases and rankings.
- Transparent title/abstract screen followed by manual shortlist review.

### 2.3 Audit-safe outputs

Raw subscription exports contain abstracts and are not redistributed in the repository. The committed outputs contain bibliographic metadata, query membership, screening flags, and counts only:

- `03_results/prior-art/subscription_search_log.csv`
- `03_results/prior-art/subscription_surgical_queries.csv`
- `03_results/prior-art/subscription_records.csv`
- `03_results/prior-art/subscription_core_records.csv`
- `03_results/prior-art/subscription_new_vs_openalex.csv`
- `03_results/prior-art/subscription_key_references.csv`

### 2.4 Retrieval and screening summary

| Quantity | Value |
|---|---:|
| Scopus exported rows, including ranking duplicates | 1,548 |
| WoS exported rows | 775 |
| Unique records after DOI/title de-duplication | 882 |
| Records passing the broad core screen | 200 |
| Subscription records absent from the earlier OpenAlex set | 636 |
| Core records absent from the earlier OpenAlex set | 75 |

The 200-record core set is deliberately broad and includes background papers. The closest-prior-art shortlist below is the decision-relevant set.

---

## 3. Broad query counts

Counts are total database hits, not additive across queries.

| ID | Concept | Scopus | WoS |
|---|---|---:|---:|
| Q01 | D2F transition + prediction/regionalization | 84 | 61 |
| Q02 | DFAA/DWAA + prediction/regionalization | 94 | 78 |
| Q03 | D2F + HYSETS/Caravan/CAMELS | 0 | 0 |
| Q04 | D2F + validation/leakage/scoring | 3 | 2 |
| Q05 | D2F + occurrence/timing/horizon | 55 | 64 |
| Q06 | Copula + extremes + ungauged/regionalization | 33 | 49 |
| Q07 | Copula + drought/flood + transition probability | 32 | 47 |
| Q08 | Copula + HYSETS/Caravan/CAMELS | 2 | 2 |
| Q09 | Ungauged/regionalization + drought/flood + prediction | 55 | 55 |
| Q10 | Compound/consecutive events + ungauged/regionalization | 4 | 4 |
| Q11 | HYSETS + drought/flood/transition/copula | 3 | 3 |
| Q12 | Caravan + drought/flood/transition/copula | 176 | 125 |
| Q13 | CAMELS + drought + flood | 8 | 10 |
| Q14 | Data/target leakage + hydrology/ungauged, refined | 7 | 5 |
| Q15 | Spatial CV + hydrology/catchment/ungauged | 45 | 42 |
| Q16 | Proper scoring/CRPS + hydrology/extremes | 97 | 100 |
| Q17 | Drought/flood hazard forecast at catchment scale | 59 | 48 |
| Q18 | Drought/flood survival prediction | 55 | 80 |

**Important:** Q03 returning zero in both databases means that no indexed record explicitly combines the D2F terms with HYSETS, Caravan, or CAMELS under this query. It does not mean those datasets are unused in hydrology; Q11–Q13 show that they are widely used.

---

## 4. Surgical novelty tests

These queries are more informative than the broad counts.

| ID | Exact concept | Scopus | WoS | Interpretation |
|---|---|---:|---:|---|
| S1 | D2F terms **and** ungauged/PUB | **0** | **0** | No explicit D2F–ungauged study found |
| S2 | D2F terms **and** regionalization/regionalisation | **2** | **0** | Scopus records are sub-basin characterization, not ungauged prediction |
| S3 | D2F terms **and** copula | **12** | **12** | Copula-based D2F analysis is established |
| S4 | D2F prediction **and** cross-validation/proper scoring/CRPS/calibration | **1** | **1** | One general operational forecast record; not D2F probabilistic validation |
| S5 | D2F **and** catchment attributes/pseudo-ungauged/target leakage/nested or spatial-block validation | **1** | **1** | Only Gu et al. (2026), which characterizes propagation rather than forecasting |

**Novelty boundary:** the white space is not “D2F + copula” or “D2F + prediction.” It is the combination of **pseudo-ungauged transfer, issue-time-available predictors and donor histories, conditional occurrence/timing probabilities, event-level proper scores, nested spatial-block rolling-origin validation, separately attributed leakage/optimism diagnostics, and external cross-dataset validation**.

---

## 5. Closest prior art and precise differentiation

| Study | DOI | What it already does | Why it is not the proposed paper |
|---|---|---|---|
| **Anderson et al. (2026), ERL** | `10.1088/1748-9326/ae6d19` | Conditional probability of large streamflow swings by severity, duration, and season in 4,299 European catchments | No prospective forecast, pseudo-ungauged transfer, or event-level probabilistic validation |
| **Ding et al. (2026), Nature Communications** | `10.1038/s41467-026-77272-y` | Shows that antecedent drought development predicts subsequent extreme precipitation globally | Target is precipitation, not hydrological flood onset; no ungauged catchment transfer |
| **Gu et al. (2026), JHRS** | `10.1016/j.ejrh.2026.103875` | Meteorological-to-hydrological D2F propagation, delay, and attenuation in 1,034 near-natural catchments using attributes | Event matching and association analysis, not issue-time probabilistic forecasting or held-out catchment validation |
| **Yu et al. (2026), JHRS** | `10.1016/j.ejrh.2026.104002` | Vine-copula dry–wet index plus XGBoost-SHAP monthly early warning in Huzhou | Copula + early warning is no longer novel; no pseudo-ungauged transfer, calibration, or proper scores |
| **Liu et al. (2022), Journal of Hydrology** | `10.1016/j.jhydrol.2022.128115` | Probabilistic sequential drought–fluvial identification, transition probability, and flood-severity prediction at two stations | Probabilistic D2F prediction exists; no large-sample spatial or ungauged validation |
| **Wang et al. (2026), JHRS** | `10.1016/j.ejrh.2026.103881` | Cascaded CNN–LSTM classifier and intensity model for DFAA in the Hanjiang Basin | ML DFAA forecasting is published; no ungauged transfer or probabilistic calibration |
| **Li et al. (2026), JGR Atmospheres** | `10.1029/2026JD046625` | ECMWF S2S predictability of three DFAA events; shows transition/flood skill degrades with lead | Numerical ensemble forecasting, not statistical regionalization |
| **Wang et al. (2026), Water** | `10.3390/w18050635` | Probabilistic S2S verification of one 2024 Henan D2F event using Brier skill | Single event; no ungauged catchment transfer |
| **Wang et al. (2026), Scientific Reports** | `10.1038/s41598-026-79576-x` | PSO-optimized ML ensembles and extreme-value combination for seasonal MSDFAI prediction in the upper Hanjiang | Strong temporal baseline, but predicts an index rather than observed flood onset; no spatial transfer or probabilistic calibration |
| **Jin et al. (2022), SERRA** | `10.1007/s00477-021-02096-9` | Runoff forecasting plus MCMC logistic low–high/high–low transition probabilities at four Hanjiang stations | Gauged transition-probability prediction already exists; no regionalization |
| **Lugtmeijer et al. (2026), SSRN preprint** | `10.2139/ssrn.6431269` | Event-coincidence and copula dependence analysis of D2F transitions in 16 European basins | Closest recent copula-transition preprint; no predictive spatial CV or pseudo-ungauged transfer |
| **Yan et al. (2025), Water Research** | `10.1016/j.watres.2025.124433` | Reverse distributions/copulas for rarity-based DFAA identification and classification | Definition/rarity method, not forecasting |
| **Fu et al. (2026), JHRS** | `10.1016/j.ejrh.2026.103554` | Nonstationary GAMLSS–copula DFAA risk and joint return periods in the Pearl River Basin | Retrospective risk analysis, not forecast validation |
| **Wu et al. (2017), JESS** | `10.1007/s12040-017-0824-0` | Seasonal drought–flood alternation with multivariate L-moments and bivariate copulas | Joint copula analysis predates the project; no lead-time prediction |
| **Fang et al. (2019), IJC** | `10.1002/joc.5929` | Copula joint return periods for inter-seasonal dry/wet combinations | Risk characterization, not operational forecasting |
| **Samaniego et al. (2010), WRR** | `10.1029/2008WR007695` | Copula-based dissimilarity and ensemble streamflow prediction in ungauged basins | Copula + ungauged is established; target is streamflow, not D2F onset |
| **Almeida et al. (2016), HESS** | `10.5194/hess-20-887-2016` | Joint probability distributions of regionalized-signature errors in 84 MOPEX catchments | Dependence/uncertainty accounting in regionalization predates this project; not D2F-specific |
| **Durocher et al. (2018), Journal of Hydrology** | `10.1016/j.jhydrol.2018.10.011` | ROI/GLS flood-quantile regionalization with copula intersite correlation at 771 Canadian sites | Rigorous probabilistic ungauged RFFA, but static flood quantiles rather than D2F onset |
| **Lan et al. (2025), Journal of Hydrology** | `10.1016/j.jhydrol.2024.132364` | Similarity regionalization plus vine copulas for flow-duration-curve prediction in nine MOPEX basins | Recent copula-regionalization precedent; small sample and different target |
| **Brunner et al. (2025), ERL** | `10.1088/1748-9326/ade72c` | Only 10% and 25% of meteorological dry-to-wet transitions propagate to hydrological transitions at monthly and annual scales | Meteorological transitions are a poor proxy for hydrological D2F; predictor validity must be demonstrated |
| **Nearing et al. (2024), Nature** | `10.1038/s41586-024-07145-1` | Global AI flood forecasting in ungauged watersheds up to five-day lead | Strong flood-PUB baseline, but not D2F-specific |
| **Götte & Brunner (2024), WRR** | `10.1029/2023WR036504` | D2F occurrence, transition length, and hydroclimatic/regulation drivers in CONUS | Characterization only |
| **Matanó et al. (2024), ERL** | `10.1088/1748-9326/ad4b46` | Global compound/consecutive drought–flood occurrence, severity, and timing in 8,255 catchments | Characterization only |
| **Muñoz-Castro et al. (2026), HESS** | `10.5194/hess-30-825-2026` | Shows KGE does not guarantee D2F detection; timing skill is decisive | Model simulation study; supports the need for D2F-specific validation |

### 5.1 What changed relative to the earlier memo

The earlier memo correctly identified Anderson et al. (2026) and Liu et al. (2022) as major constraints. The subscription search and independent DOI checks add seven constraints that must now be cited explicitly:

1. **Ding et al. (2026):** antecedent drought development already has demonstrated predictive information for subsequent extreme precipitation.
2. **Gu et al. (2026):** catchment attributes and meteorological-to-hydrological D2F propagation across 1,034 catchments are already studied.
3. **Yu et al. (2026):** copula-based dry–wet indexing plus XGBoost early warning is already published.
4. **Yan et al. (2025) and Fu et al. (2026):** rarity-based and nonstationary copula treatments already cover advanced D2F definition/risk analysis.
5. **Wang et al. (2026, Scientific Reports), Jin et al. (2022), and Lugtmeijer et al. (2026 preprint):** seasonal ML index prediction, gauged transition-probability prediction, and recent copula-transition dependence analysis already exist.
6. **Brunner et al. (2025):** meteorological transitions propagate weakly to hydrological transitions, so meteorological predictors cannot be assumed valid.
7. **Almeida et al. (2016), Durocher et al. (2018), and Lan et al. (2025):** dependence-aware regionalization and copula-based ungauged prediction are mature methodological baselines.

These papers rule out several fallback novelty claims. The manuscript cannot retreat to “we use antecedent drought information,” “we use catchment attributes,” “we combine copulas and ML,” “we model nonstationary D2F risk,” or “we predict transition probabilities.”

---

## 6. Defensible objective and hypotheses

### 6.1 Primary objective

> Determine whether retrospective D2F copula dependence adds out-of-sample, target-available probabilistic forecast skill for hydrological flood onset in pseudo-ungauged catchments beyond static attributes, antecedent drought state, season, and persistence; quantify leakage inflation and identify the hydroclimatic domain of transfer.

For the WRR revision this is implemented as exactly three objectives: (1) construct the leakage-free, response-independent issue-time prediction problem; (2) test incremental probabilistic dependence value and leakage inflation against matched baselines; and (3) establish the spatial, temporal, external, and hydroclimatic domain of transfer. Full wording and completion criteria are in `05_documents/wrr_revision_design.md` §3.

### 6.2 Testable hypotheses

- **H1 — Operational gap:** Retrospective dependence estimated from complete drought–flood pairs overstates the skill available at a real forecast issue time.
- **H2 — Incremental value:** A leakage-free dependence-augmented model improves 30-day Brier and 90-day integrated Brier scores over an otherwise matched direct attribute-plus-forcing model in runoff-responsive catchments; in other regions it adds no skill.
- **H3 — Optimism:** Target-derived dependence, future donor outcomes, random rather than blocked validation, and outcome-selected cohorts each inflate apparent skill, with separately identifiable effects under matched comparisons.
- **H4 — Domain of transfer:** Skill is highest in humid/runoff-responsive and predictable snowmelt regimes and weakest in arid, strongly regulated, or high-memory catchments.

A rigorous negative result for H2 is publishable if the validation is strong and the leakage comparison is transparent.

### 6.3 Novelty statement to use

> To our knowledge, no study has tested whether retrospective drought–flood dependence adds target-available, out-of-sample probabilistic forecast skill for hydrological flood onset in pseudo-ungauged catchments beyond antecedent drought development and catchment attributes, using nested spatial validation, event-level proper scores, a target-leakage audit, and external cross-dataset validation.

Avoid “first,” “novel copula,” “novel D2F probability,” and “operational early-warning system” unless the new validation actually supports those claims.

---

## 7. Validation-centric study design

Validation is the contribution. It must be designed before model fitting.

### 7.1 Define the forecast problem at issue time

The consolidated protocol in `05_documents/wrr_revision_design.md` supersedes the provisional horizon and sampling choices in this memo.

- **Issue time `t0`:** one primary index issue per forcing-defined drought episode, at the first qualifying day after the minimum episode duration; weekly updates are secondary.
- **Primary occurrence horizon:** 30 days.
- **Primary trajectory horizon:** 90 days, requiring explicit no-event/censoring treatment.
- **Reported cumulative horizons:** 14, 30, 60, and 90 days.
- **Seven-day results:** treat as conditional hazard only unless genuine forecast-time meteorological covariates are available; do not call reanalysis a forecast.
- **Co-primary outcomes:** 30-day Brier score and 90-day integrated Brier score. CRPS is related secondary evidence, not independent confirmation.
- **Secondary outcome:** full time-to-flood-onset distribution, including an explicit no-flood-by-90-days category and separately handled administrative censoring.
- **Unit of inference:** catchment–drought episode at issue time, with inference clustered by catchment and calendar/spatial block.

Do **not** define the issue time using the future drought end. Do **not** use donor outcomes that become available after `t0`; spatial exclusion alone does not establish issue-time causality.

### 7.2 Use only target-available predictors

Allowed in a pseudo-ungauged target basin:

- static catchment attributes;
- meteorological forcing and derived drought/wetness states available up to `t0`;
- season and large-scale climate indices available at issue time;
- donor information learned exclusively from training folds.

Forbidden as predictors:

- target streamflow;
- target D2F pairs;
- target Kendall's tau, copula family, theta, marginals, AIC/BIC, or goodness-of-fit;
- any variable computed using observations after `t0`.

Target streamflow is used **only to construct labels and evaluate forecasts**.

### 7.3 Rebuild the cohort independently of the response

Use all catchments satisfying data-quality, forcing, attribute, record-length, and regulation criteria. Include catchments with zero D2F events. The current 152-basin set is outcome-selected and cannot estimate occurrence or ungauged performance.

### 7.4 Nested spatial and temporal validation

**Primary outer validation:**

- Use nested spatial-block rolling-origin validation: hold out whole catchments/blocks at each temporal origin.
- Require donor issue windows to satisfy `s + 90 <= t0` and donor labels to be available by `t0`.
- Apply a spatial exclusion buffer based on catchment connectivity/correlation, not convenience.
- Purge at least 90 days and embargo overlapping drought episodes.
- Keep every preprocessing step, feature selection, threshold, hyperparameter choice, regionalization fit, copula-family choice, and probability calibration inside causal inner training folds.
- Report origin/fold-to-fold variation and pooled out-of-fold predictions.

**Secondary operational validation:**

- Use a final-years holdout and a combined leave-region-and-final-years-out test if sample size permits.
- Respect publication latency for reanalysis and satellite products.
- Report performance by period, including the most recent years.
- Do not let temporal autocorrelation inflate effective sample size.
- Describe observed/reanalysis-driven tests as issue-time-causal hindcasts, not meteorological forecasts, unless genuine forecast inputs were issued in real time.

**External validation:**

- Develop on HYSETS.
- Test on non-overlapping CARAVAN catchments with harmonized attributes/forcing and the same event definition.
- Explicitly remove HYSETS/CAMELS overlap and document source-region differences; CARAVAN contains HYSETS, so a naïve HYSETS-versus-CARAVAN split is invalid.
- Report an area-of-applicability/extrapolation diagnostic and subgroup transfer for snow/rain, arid/humid, and regulated/natural catchments.

### 7.5 Pre-specify the model comparison

| Model | Target information | Role |
|---|---|---|
| Seasonal climatology | None | Mandatory baseline |
| Persistence/recent drought state | Target-available dynamics | Mandatory baseline |
| Static attributes only | Attributes | Tests regionalization signal |
| Attributes + antecedent forcing/drought state | Target-available | Strong direct baseline |
| Attribute-only hybrid k-NN | No target tau | Leakage-free similarity baseline |
| Predicted-tau hybrid k-NN | Tau predicted from training only | Operational copula candidate |
| Regionalized two-stage copula/survival model | Training-only parameters | Main methodological candidate |
| Observed-target-tau k-NN | Uses target tau | Target-informed diagnostic only; not assumed to outperform shrinkage and never a main result |

The direct model should be a probabilistic two-stage model: occurrence plus conditional timing, or discrete-time survival. The decisive comparison must use the same learner family, issue cases, preprocessing, and tuning budget for the direct and dependence-augmented models. The copula path must be compared against the direct model, not assumed superior.

### 7.6 Proper scoring and calibration

**Co-primary metrics:**

- **30-day Brier score** for early occurrence.
- **90-day integrated Brier score** for the occurrence-and-timing trajectory, with Brier skill relative to training-only climatology.

CRPS is a related secondary representation, not independent confirmation: for fully observed event times it is the integral of threshold Brier scores. Handle censoring explicitly or by inverse-probability-of-censoring weighting fitted inside training folds. Claim incremental dependence value only if both Brier endpoints improve with simultaneous paired uncertainty intervals.

**Required supporting metrics:**

- Brier score at 14/30/60/90 days;
- log score, including an explicit “no event by 90 days” category;
- reliability diagram, calibration intercept and slope, Brier decomposition, and randomized probability-integral-transform diagnostics;
- expected calibration error, sharpness, and 50/80/90% interval coverage and width;
- PR-AUC for occurrence, as a secondary discrimination measure;
- interval score;
- hit rate, false-alarm rate, and lead time at operationally relevant probability thresholds.

Kendall-tau/theta prediction error is a diagnostic only. It is not evidence of flood-prediction skill.

### 7.7 Uncertainty and significance

- Spatial/calendar block bootstrap for confidence intervals on skill differences, retaining complete drought episodes and constructing simultaneous intervals for the co-primary endpoints.
- Episode clustering or cluster-robust uncertainty for repeated issue times in secondary analyses.
- Report the distribution across origins and outer folds, not only a pooled average.
- Use a pre-specified hierarchical test or multiplicity control for secondary horizons and subgroups.
- Report effective independent episode counts, catchment counts, origins, and prospective precision; do not treat thousands of correlated days as independent samples.

### 7.8 Leakage and ablation audit

Pre-specify these comparisons:

1. Observed-target-tau k-NN versus predicted-tau k-NN versus attribute-only k-NN.
2. Retrospective drought-end target versus issue-time target.
3. Full predictor set versus static attributes only.
4. Copula path versus direct probabilistic model.
5. Random versus spatial-block validation, reported as a diagnostic of optimism.
6. With versus without future-derived features, as an explicit leakage demonstration.

The difference between a target-informed benchmark and a leakage-free model is **not**, by itself, a clean estimate of leakage inflation: it also includes estimator noise, shrinkage, and architecture differences. Estimate target-response, temporal, spatial-validation, and outcome-selection optimism separately under matched architectures and test cases. Do not call observed-target-tau k-NN a guaranteed upper bound.

### 7.9 Sensitivity analyses

**Threshold correction:** the current “Q30/90-day” setting means a **Q30 drought threshold**, a flood threshold equal to the **40th percentile of annual maxima**, and a **90-day transition window**. It does **not** mean a Q90 flood threshold (`02_scripts/00_config.R`; `02_scripts/02_diagnose_d2f.Rmd`). The revised study must predeclare a primary impact-relevant flood definition and test alternatives.

- Drought trigger: SPI, SPEI, soil-moisture proxy, and regionalized hydrological state.
- Flood threshold: Q70/Q85/Q90/Q95 or quantile-based alternatives.
- Transition window: 30/60/90/180 days.
- Issue frequency and overlapping-window handling.
- Natural versus regulated catchments.
- Spatial block size and exclusion buffer.
- Record length and missing-data thresholds.

Anderson et al. (2025, `10.5194/hess-29-6069-2025`) and Yan et al. (2025) make definition sensitivity mandatory.

### 7.10 Proposed pre-registration gates

Finalize these before fitting the revised models:

1. **Skill gate:** leakage-free primary model has positive 30-day Brier and 90-day integrated Brier skill over seasonal/drought-state climatology, with spatial/calendar block-bootstrap uncertainty reported.
2. **Calibration gate:** calibration-in-the-large and slope meet pre-specified equivalence margins and reliability error meets a fixed tolerance; thresholds are fixed before seeing outer-fold results.
3. **Dependence-value gate:** the dependence-augmented model improves both co-primary Brier endpoints over the matched direct model with paired simultaneous intervals. If not, report that retrospective dependence adds no demonstrated operational value.
4. **Transfer gate:** non-overlapping external CARAVAN skill remains positive, with a pre-specified allowable degradation relative to HYSETS.
5. **Leakage gate:** target-, temporal-, spatial-, and selection-optimism diagnostics are reported separately; no target/future-informed result supports operational claims.

If the skill gate fails, the paper should be framed as a rigorous negative result and a validation framework, not as a successful prediction system.

---

## 8. What the current HYSETS/Caravan assets can support

| Asset | Role in revised study |
|---|---|
| HYSETS daily streamflow | Labels and evaluation only |
| HYSETS forcing | Target-available antecedent state predictors |
| HYSETS attributes | Static predictors and similarity/domain features |
| HYSETS boundaries | Spatial folds and buffers |
| CARAVAN streamflow/forcing/attributes | External non-overlapping validation |
| Current 152-basin copula results | Response-selected retrospective diagnostic only; not an operational result or guaranteed upper bound |

The minimum viable study does not require more streamflow. It requires a leakage-free issue-time table, nested spatial-block rolling-origin validation, proper scores, and a non-overlapping CARAVAN test set.

---

## 9. Claims to avoid

Do not claim:

- that copulas are novel;
- that D2F probability is novel;
- that antecedent drought information is a new predictor;
- that combining copulas and ML is new;
- that the 152-basin set demonstrates ungauged skill;
- that observed target tau is available in an ungauged basin;
- that parameter prediction equals flood-onset prediction;
- that good copula goodness-of-fit implies forecast skill;
- that the framework is operational before event-level probabilistic validation.

---

## 10. Limitations of this search

1. Scopus and WoS were searched directly, but CNKI and Google Scholar were not. DFAA has a large Chinese-language literature.
2. Scopus preprints were not searched separately.
3. Screening used indexed titles/abstracts and available metadata. ScienceDirect full texts presented a CAPTCHA; detailed validation claims for some Elsevier papers require full-text confirmation.
4. Zero hits in a field-tagged query are strong novelty signals but not proof that no closely related study exists under different terminology.
5. The 2026 literature is moving quickly; rerun the surgical queries immediately before submission.

---

## 11. Immediate next actions

1. Approve and encode the three objectives, estimand, trigger, issue rule, severity window, horizons, hypotheses, and numerical gates in `05_documents/wrr_revision_design.md`.
2. Locate and verify the external/processed HYSETS inputs and resolve their provenance and CRS.
3. Freeze the response-independent cohort and nested spatial-validation plan before fitting any model.
4. Build the issue-time table with explicit censoring and no target-streamflow predictors.
5. Run the matched leakage-free baselines and the leaky oracle diagnostic.
6. Harmonize a genuinely non-overlapping CARAVAN external test set.
7. Update the manuscript introduction and novelty statement using the closest-prior-art table above.
8. Rerun surgical queries S1–S5 in Scopus/WoS immediately before submission.
