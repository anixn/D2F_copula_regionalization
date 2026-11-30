# WRR Study Protocol v1

**Title:** Does retrospective drought–flood dependence improve ungauged flood-onset prediction? A leakage-free spatial–temporal validation study

**Version:** 1.0-draft  
**Status:** Draft for review; not approved, not executed  
**Prepared:** 2026-11-30  
**Author:** Ankit Deshmukh  
**Target journal:** Water Resources Research

---

## Contents

1. Document control and scope
2. Scientific problem and novelty
3. Three objectives and success criteria
4. Hypotheses and falsification conditions
5. Estimand and prediction problem
6. Data requirements and readiness
7. Cohort and issue-time construction
8. Models and comparison ladder
9. Validation strategy
10. Metrics, calibration, and uncertainty
11. Leakage and optimism attribution
12. Acceptance gates
13. Potential outcomes and paper framing
14. Threats to validity and mitigations
15. Deliverables
16. Work plan
17. Decisions requiring approval
18. Evidence trail

---

## 1. Document control and scope

### 1.1 What this protocol fixes

This document specifies, before modelling:

- the scientific claim and its boundaries;
- three objectives and their completion criteria;
- testable hypotheses and falsification conditions;
- the prediction target, issue time, and estimand;
- the data contract and cohort rules;
- the model comparison and validation design;
- the co-primary metrics, calibration requirements, and uncertainty procedure;
- the leakage and optimism attribution experiments;
- the acceptance gates and the interpretation of each possible outcome.

### 1.2 What this protocol does not do

- It does not report results.
- It does not select the final cohort.
- It does not fit or tune models.
- It does not assert that the local data are sufficient until the readiness gates in §6.5 pass.
- It does not claim real-time forecast skill from reanalysis-driven hindcasts.

### 1.3 Versioning rule

Any change to the estimand, cohort rule, primary metrics, validation structure, or acceptance gates after approval must be recorded in `PROJECT_STATUS.md` with date, reason, and impact, and the affected analyses must be rerun.

---

## 2. Scientific problem and novelty

### 2.1 The problem

Drought-to-flood (D2F) transitions are established phenomena. What is not established is whether the **dependence structure estimated retrospectively from complete drought–flood pairs** contains information that is:

- available at a real decision time;
- not already contained in catchment attributes, antecedent forcing, season, or persistence;
- transferable to catchments treated as ungauged;
- calibrated and probabilistically honest.

The legacy study estimated copula parameters from complete event pairs and regionalized them with attributes. That design has three defects for an operational claim:

1. It conditions on a flood having occurred and on the drought having ended.
2. It selects catchments on observed D2F pairs and significant dependence.
3. It uses the target basin's observed Kendall's tau in the hybrid k-NN.

### 2.2 What is not novel

The following are already published and must not be claimed:

| Established element | Representative constraint |
|---|---|
| D2F occurrence, timing, and hydroclimatic drivers | Götte & Brunner (2024); Matanó et al. (2024) |
| D2F event-definition sensitivity | Anderson et al. (2025) |
| Conditional transition probability | Anderson et al. (2026) |
| Antecedent drought as a predictor | Ding et al. (2026) |
| Meteorological-to-hydrological D2F propagation with attributes | Gu et al. (2026) |
| Copula plus ML early warning | Yu et al. (2026) |
| Probabilistic sequential D2F prediction | Liu et al. (2022) |
| Copula-based ungauged prediction | Samaniego et al. (2010); Durocher et al. (2018); Lan et al. (2025) |
| Spatial cross-validation and data leakage | Roberts et al. (2017); Meyer & Pebesma (2021); Stock (2023, 2025) |
| Proper probabilistic scoring | Gneiting & Raftery (2007); Laio & Tamea (2007) |

### 2.3 The defensible contribution

> **A leakage-free, issue-time test of whether retrospective D2F dependence adds calibrated, transferable probabilistic information for flood onset in pseudo-ungauged catchments, with explicit attribution of target, temporal, spatial, and selection optimism.**

The contribution is the **conditional value of dependence**, not the use of a copula. The study must be able to conclude that dependence adds nothing.

### 2.4 Claim boundaries

| Claim | Permitted? |
|---|---|
| “We quantify whether retrospective D2F dependence has operational value” | Yes |
| “We identify where that value transfers” | Yes, if Objective 3 is executed |
| “We quantify optimism from target, temporal, spatial, and selection leakage” | Yes |
| “Copulas are novel” | No |
| “D2F probability is novel” | No |
| “We provide an operational early-warning system” | No |
| “We demonstrate real-time forecast skill” | No, unless genuine forecast inputs are used |
| “We establish a first” | No, unless priority is rechecked immediately before submission |

### 2.5 Manuscript-ready novelty paragraph

> Retrospective studies have characterized drought–flood dependence and estimated conditional transition probabilities, while separate work has regionalized catchment signatures and developed probabilistic dry–wet forecasts. What remains unresolved is whether dependence estimated from complete drought–flood pairs adds decision-relevant information when the target catchment is treated as ungauged and predictions are issued before the drought ends. We address this question using a response-independent cohort and issue schedule, predictors restricted to information available at the forecast origin, and event-level probabilistic predictions evaluated in spatially separated catchments. We compare a dependence-augmented model with an otherwise matched direct probabilistic model, isolate optimism from target-derived dependence and temporally or spatially invalid validation, and identify the hydroclimatic conditions under which any incremental gain is calibrated and transferable.

---

## 3. Three objectives and success criteria

### Objective 1 — Construct a leakage-free, decision-relevant prediction problem

**Statement**

> Estimate calibrated issue-time probabilities of hydrological flood onset and timing during accessible drought by constructing a response-independent catchment–issue-time dataset in which drought severity is known only up to the issue time, predictors are available in a pseudo-ungauged configuration, and training outcomes are restricted to information available at the forecast origin.

**Required design elements**

- Cohort eligibility independent of D2F outcomes, dependence significance, and copula fit.
- Inclusion of drought episodes followed by no flood.
- One primary index issue per drought episode.
- Trailing-window drought severity ending at the issue time.
- No target streamflow, target tau, target copula parameters, future drought end, or future forcing in operational predictors.
- Explicit right-censoring and complete-follow-up rules.

**Completion criteria**

1. Every eligible catchment can generate prediction opportunities regardless of whether a flood occurs.
2. Every operational feature has a documented issue-time availability rule.
3. The cohort-attrition table contains no response-derived eligibility field.
4. The issue-time and retrospective targets can be compared without sharing target-fitted information.
5. Automated leakage assertions in §11.3 pass.

---

### Objective 2 — Test the incremental probabilistic value of dependence

**Statement**

> Determine whether a dependence-augmented model predicts flood occurrence and timing more accurately and with better calibration than strong target-available baselines in held-out catchments, and separately quantify target-response, temporal, spatial-validation, and outcome-selection optimism.

**Required comparison**

- Identical issue cases for all main models.
- Identical learner family, preprocessing, tuning budget, and calibration treatment for the decisive direct-vs-dependence comparison.
- Observed-target-tau k-NN used only as a target-informed diagnostic.
- Explicit future-donor and future-feature oracles used only to demonstrate leakage.

**Completion criteria**

1. M0–M6 are evaluated on the same outer predictions.
2. Co-primary scores and their paired simultaneous intervals are reported.
3. Calibration and sharpness are reported, not only discrimination.
4. The four optimism components are reported separately.
5. The result is reported whether dependence helps, is neutral, or harms.

---

### Objective 3 — Establish the domain of transfer

**Statement**

> Determine the calibration, uncertainty, and hydroclimatic domain over which any dependence-related value transfers under nested spatial-block rolling-origin validation and an untouched external catchment sample.

**Required design elements**

- Predeclared geographic/hydrologic outer blocks.
- Spatial exclusion buffers based on connectivity or correlation.
- Rolling forecast origins with causal donor histories.
- Final-years and combined region–time stress tests.
- De-duplicated external catchments.
- Predeclared hydroclimatic strata and area-of-applicability diagnostics.

**Completion criteria**

1. Spatial, temporal, and external transfer are reported with uncertainty.
2. Fold- and origin-level variability is shown, not only pooled averages.
3. Failure domains are reported.
4. Extrapolating catchments are flagged.
5. The supported domain is stated in the conclusions.

---

## 4. Hypotheses and falsification conditions

### 4.1 Primary question

> Does regionalized retrospective D2F dependence add calibrated, properly scored issue-time information for flood onset in pseudo-ungauged catchments?

### 4.2 Hypotheses

| ID | Hypothesis | Falsified if |
|---|---|---|
| H1 | Issue-time models using causal donor histories have less skill than retrospective target-informed benchmarks. | Issue-time and retrospective skill are indistinguishable under matched evaluation. |
| H2 | A leakage-free dependence-augmented model improves 30-day Brier and 90-day integrated Brier over an otherwise matched direct model in at least part of the hydroclimatic domain. | No prespecified stratum shows a positive paired improvement with uncertainty excluding zero. |
| H3 | Target-derived dependence, future donor outcomes, random validation, and outcome-selected cohorts each inflate apparent skill, and the effects are separately identifiable. | The matched ablations show no material or attributable optimism. |
| H4 | Transfer is strongest in humid/runoff-responsive and seasonally predictable snowmelt regimes and weakest in arid, regulated, or high-memory catchments. | Skill is uniform across predeclared strata or the predicted ordering does not hold. |

### 4.3 Falsification discipline

- H2 is allowed to fail. A rigorous null result satisfies the study.
- No hypothesis may be reworded after outer-fold scores are seen.
- Subgroup findings are secondary unless a multiplicity-aware test is prespecified.
- A positive parameter-prediction result does not rescue a failed H2.

---

## 5. Estimand and prediction problem

### 5.1 Notation

| Symbol | Meaning |
|---|---|
| `t0` | Forecast issue time |
| `x(t0)` | Predictors available at `t0` |
| `F` | First day after `t0` on which observed streamflow exceeds the flood threshold |
| `T = F − t0` | Time to flood onset, days |
| `Y_H = 1{T ≤ H}` | Flood occurrence by horizon `H` |
| `S(t0)` | Drought severity over a trailing window ending at `t0` |

### 5.2 Primary estimand

For catchment `i` and drought episode `e`:

```text
P(T ≤ 30 | x_i(t0), attributes_i, donor training data)
```

plus the full discrete-time survival distribution over `h = 1, …, 90`.

The two co-primary targets are:

1. **30-day occurrence probability.**
2. **The 90-day cumulative probability trajectory.**

### 5.3 Horizons

| Horizon | Role |
|---|---|
| 14 days | Secondary decision lead |
| 30 days | **Primary occurrence horizon** |
| 60 days | Secondary decision lead |
| 90 days | **Primary trajectory endpoint** and maximum follow-up |

The 14-day and 90-day ambiguity in earlier drafts is resolved here: 30 days is the primary occurrence endpoint; 90 days is the primary trajectory endpoint.

### 5.4 Endpoint interpretation

The endpoint is:

> **Hydrological flood onset during or following a forcing-defined drought.**

It is not necessarily a literal hydrological drought-end-to-flood transition. A flood can occur before hydrological drought termination, and drought can end without a flood. A composite drought-termination-plus-flood endpoint would require a second event time and a different censoring scheme; it is outside the primary design.

### 5.5 Issue time and drought trigger

**Recommended primary definition**

- Index: 90-day standardized `P − PET` anomaly.
- Climatology: fitted on the development period only.
- Trigger: index ≤ −1.0.
- Minimum duration: 14 consecutive qualifying days.
- Index issue: 00 UTC on day 14.
- Severity: trailing 30-day anomaly.
- Weekly updates within the same episode: secondary analysis only.

**Alternatives for sensitivity**

- SPI at 1, 3, 6, and 12 months.
- Root-zone soil-moisture percentile.
- Regionalized donor-based hydrological drought state.
- Streamflow-defined drought as a **partially gauged benchmark only**, never as the primary ungauged trigger.

### 5.6 Flood threshold

**Recommended primary definition**

- Threshold: 90th percentile of annual maxima, estimated on the development period.
- Interpretation: approximately a 10-year annual-maxima exceedance level.
- It must be described as an annual-maxima quantile, **not** as “Q90 daily flow.”

**Important pseudo-ungauged constraint**

An observed target annual-maxima threshold is unavailable in a genuinely ungauged basin. The primary operational model must therefore either:

1. use a threshold regionalized from donor catchments, with threshold prediction evaluated separately; or
2. treat the observed-threshold label as an evaluation abstraction and state that limitation explicitly.

This choice is a **DECISION** item in §17.

### 5.7 Censoring and follow-up

| Situation | Rule |
|---|---|
| Complete 90-day follow-up, no flood | Valid negative for `Y_H` at every `H ≤ 90`; explicit `>90 days` category |
| Flood within 90 days | Event at `T`; first flood only |
| Unverifiable streamflow gap in the window | Exclude the window under a prespecified rule, never code as no-flood |
| End of record before 90 days | Administrative censoring; sensitivity analysis with training-fold weights |
| Overlapping issue windows | Primary analysis uses one index issue per episode |

### 5.8 Occurrence–timing decomposition

For interpretation only:

```text
P(flood by H) = P(flood within 90 days) × P(T ≤ H | flood within 90 days).
```

This is not a forecasting model. The preferred implementation is discrete-time survival with an explicit no-event mass.

---

## 6. Data requirements and readiness

### 6.1 Measured local inventory

The local source root is `D:/Datasets/Caravan_2025/`.

| Asset | Measured content |
|---|---|
| HYSETS daily files | 12,162 CSV files |
| Rows per file | 26,662 daily rows |
| Period | 1951-01-01 to 2023-12-30 |
| Columns per file | 42 |
| Combined static attributes | 216 |
| Caravan climate attributes | 12,162 × 15 |
| HydroATLAS attributes | 12,162 × 197 |
| Gauge metadata | 12,162 × 6 |
| Boundary polygons | 12,162 valid, non-empty |
| Boundary IDs matching time series | 12,162 |
| Boundary CRS | **Not declared; `.prj` absent** |
| External source files | 3,797 across six groups |

### 6.2 Streamflow coverage

| Measure | Catchments |
|---|---:|
| Complete 1981–2016 streamflow and core forcing | 1,757 |
| At least 90% streamflow completeness in 1981–2016 | 2,430 |
| No streamflow in 1981–2016 | 3,188 |
| Complete 1981–2016 but max gap >30 days elsewhere | 97 |

Median observed streamflow record length is about 15.1 years.

### 6.3 Variable contract

| Group | Columns | Unit |
|---|---|---|
| Streamflow | `streamflow` | mm/d |
| Precipitation | `total_precipitation_sum` | mm/d |
| Temperature | min/mean/max | °C |
| Dewpoint | min/mean/max | °C |
| PET | ERA5-Land and FAO-PM | mm/d |
| SWE | min/mean/max | mm |
| Solar radiation | min/mean/max | W/m² |
| Thermal radiation | min/mean/max | W/m² |
| Pressure | min/mean/max | kPa |
| Wind | U/V min/mean/max | m/s |
| Soil moisture | four layers | m³/m³ |

### 6.4 Role of each dataset

| Dataset | Role | Available to pseudo-ungauged target? |
|---|---|---|
| Target streamflow | Labels and evaluation only | No |
| HYSETS forcing | Antecedent state and drought trigger | Yes, with latency |
| Static attributes | Predictors, similarity, strata | Yes, after provenance audit |
| Boundaries | Folds, buffers, overlap | Yes, after CRS resolution |
| Gauge metadata | Coordinates, area, country | Yes |
| Donor streamflow | Training labels and dependence | Yes, if complete by `t0` |
| External streamflow | External labels | Yes, for external evaluation only |

### 6.5 Data readiness gates

Implementation must not begin until all gates pass or are explicitly waived.

| Gate | Requirement | Current state |
|---|---|---|
| D1 Identity | One stable ID across time series, attributes, boundaries | Passed |
| D2 Coverage | Date ranges, row counts, units verified | Passed |
| D3 Schema | One consistent HYSETS schema | Passed |
| D4 Provenance | Licences and source metadata recorded | **Open** |
| D5 CRS | Boundary CRS resolved | **Open** |
| D6 Regulation | Regulation status available or domain restricted | **Open** |
| D7 Latency | Forcing availability delay documented | **Open** |
| D8 Attribute provenance | Streamflow-derived attributes audited | **Open** |
| D9 External overlap | HYSETS/CAMELS overlap removed | Partially measured |
| D10 Response independence | No outcome-based eligibility | Protocol defined |

### 6.6 Known attribute risk

HydroATLAS includes `run_mm_syr`, a runoff-derived attribute. Streamflow-derived signatures can leak target information. These must be excluded or regionalized before pseudo-ungauged use. A full provenance review of all 216 attributes is required.

---

## 7. Cohort and issue-time construction

### 7.1 Eligibility criteria

A catchment is eligible if it satisfies **all** of:

1. Documented time-series, attribute, and boundary identity match.
2. At least 10 complete years of observed streamflow.
3. At least 90% streamflow completeness in its analysis period.
4. Complete forcing over all required feature and label windows.
5. Available static attributes after the leakage audit.
6. Documented regulation status, or assignment to a documented regulation stratum.
7. Sufficient complete 90-day follow-up windows to generate at least one issue.

A catchment is **not** excluded for:

- having no D2F pairs;
- non-significant Kendall's tau;
- a failed copula fit;
- absence of a flood after a drought.

### 7.2 Attrition reporting

The cohort flow diagram must report counts at each step:

```text
12,162 source files
  → identity-matched
  → record-length eligible
  → streamflow-completeness eligible
  → forcing-complete
  → attribute-complete
  → regulation-documented
  → at least one usable issue
```

Each exclusion must name a non-response criterion.

### 7.3 Issue-time table

Each row is one `catchment × episode` issue with:

- `gauge_id`, `episode_id`, `t0`;
- trigger type and index value;
- trailing severity and antecedent features;
- season and climate indices;
- static attributes;
- `T`, `Y_14`, `Y_30`, `Y_60`, `Y_90`;
- follow-up status and censoring flag;
- spatial block and origin identifiers.

### 7.4 Causal donor rule

For a test issue at `t0`, a donor issue window `[s, s + 90]` is admissible only if:

```text
s + 90 ≤ t0
```

and the donor label was released by `t0`. Donor outcomes after `t0` are a leakage oracle only.

### 7.5 Purge and embargo

- Purge at least 90 days of donor outcomes before each test origin.
- Embargo overlapping drought episodes.
- Predict each issue window once.
- Report the number of donors removed by buffer, purge, and embargo.

---

## 8. Models and comparison ladder

### 8.1 Model ladder

| ID | Model | Information | Role |
|---|---|---|---|
| M0 | Seasonal/drought-state climatology | Training-fold event rates by season and stratum | Mandatory reference |
| M1 | Persistence/recent state | Target-available drought/wetness state at `t0` | Simple dynamic baseline |
| M2 | Static attributes only | Catchment attributes | Regionalization signal |
| M3 | Direct attribute–forcing survival model | Attributes + antecedent forcing + season + climate indices | Strong operational baseline |
| M4 | Attribute-only similarity/k-NN | Attributes + donor outcomes | Leakage-free similarity baseline |
| M5 | Predicted-dependence similarity | Dependence predicted from causal donor data | Operational dependence candidate |
| M6 | Dependence-augmented survival model | M3 plus predicted regional dependence, or a censoring-aware regional copula–survival | Main candidate |
| M7 | Observed-target-tau k-NN | Target observed tau and pairs | Target-informed diagnostic only |
| M8 | Future-feature/future-donor oracle | Future drought end, future forcing, or future donor labels | Leakage demonstration only |

### 8.2 Decisive comparison

M3 versus M6 must share:

- issue cases;
- predictor matrix except for the dependence augmentation;
- learner family;
- preprocessing;
- tuning budget;
- calibration method;
- outer test folds.

### 8.3 Learner choice

Use a flexible discrete-time survival or distributional model for M3–M6. Candidate families:

- regularized discrete-time hazard regression;
- gradient boosting with a survival or binomial likelihood;
- Bayesian hierarchical survival model;
- distributional regression for time-to-event.

The same family must be used for both sides of the decisive comparison. A flexible model must not be compared with a deliberately weak linear model.

### 8.4 Dependence implementation

Two prespecified paths:

1. **Primary:** predict dependence from causal donor histories and add it to M3.
2. **Sensitivity:** fit a censoring-aware regional copula–survival model with donor uncertainty.

If a conventional copula is fitted only to completed events, it must be paired with a separate occurrence model and must not be described as a complete forecast.

### 8.5 Tuning governance

Freeze before outer evaluation:

- predictor families and transformations;
- regularization/model-complexity ranges;
- tuning metric and tie-breaking rule;
- inner-fold count and seeds;
- calibration method;
- family-selection rule;
- missing-data and extrapolation fallback rules.

All of these are fitted inside inner training folds.

---

## 9. Validation strategy

### 9.1 Unit of inference

The unit is the **catchment–drought episode**. Inference must respect clustering by catchment, episode, and calendar block. Thousands of correlated days are not independent observations.

### 9.2 Primary validation: nested spatial-block rolling-origin

**Outer structure**

```text
For each temporal origin t0 and outer spatial block:
  hold out the block's catchments at t0
  remove donors within the spatial buffer
  remove donors with s + 90 > t0
  purge overlapping outcomes and embargo episodes
  run inner spatial tuning/calibration on eligible donors
  refit on all eligible outer-training donors
  predict the held-out catchments
  store predictions, folds, and origin metadata
```

**Outer blocks**

- Geographic or hydrologic regions, predeclared.
- Fixed before fitting.
- Not defined from D2F outcomes.
- Multiple block sizes are sensitivity analyses, not independent replications.

**Buffer**

- Predeclared connectivity- or correlation-based distance.
- Report buffer definition, distance distribution, and donor counts removed.
- Test at least one alternative buffer.

**Inner folds**

- Spatial blocks within the causal outer-training set.
- Used for feature selection, hyperparameters, thresholds, family choice, and calibration.
- Repeat where computationally feasible.

**Temporal origins**

- Rolling origins across the analysis period.
- At least 90-day purge and episode embargo.
- Report performance by origin.

### 9.3 Secondary validation

| Test | Purpose |
|---|---|
| Final-years holdout | Concept drift and recent-period skill |
| Leave-region-and-final-years-out | Combined spatial–temporal stress |
| External catchments | Cross-dataset transfer |
| Random CV | Diagnostic of spatial optimism only |
| Attribute-cluster CV | Sensitivity to alternative partitioning |

### 9.4 External validation

- Develop and tune only on HYSETS training folds.
- Lock model and preprocessing before external evaluation.
- Remove HYSETS/CAMELS ID, coordinate, boundary, and signature overlap.
- Harmonize event definitions, attributes, and forcing.
- Freeze the external cohort before scoring.
- Report all-external and in-domain results separately.
- Describe the test as cross-dataset basin transfer, not independent meteorological validation.

**Measured overlap**

| External group | Files | Exact numeric overlap with HYSETS |
|---|---:|---:|
| CAMELS | 671 | 641 |
| CAMELS-AUS | 221 | 0 |
| CAMELS-BR | 870 | 3 |
| CAMELS-CL | 505 | 1 |
| CAMELS-GB | 671 | 4 |
| LAMAH | 859 | 1 |

CAMELS retains only 30 catchments after exact ID/coordinate screening. Other groups must be evaluated for boundary and signature overlap before external use.

### 9.5 Domain diagnostics

Predeclare strata:

- snow-dominated vs rain-dominated;
- arid vs humid;
- low vs high hydrological memory;
- natural/minimally regulated vs regulated/unknown;
- climate region for leave-region-out.

Compute area of applicability from training attributes and issue-time states. Flag extrapolating catchments.

### 9.6 What random CV may and may not do

Random CV may be reported as:

- a diagnostic of spatial optimism;
- a comparison with blocked CV.

It may not be:

- the headline validation;
- used to select the model;
- used to support a transfer claim.

---

## 10. Metrics, calibration, and uncertainty

### 10.1 Co-primary metrics

Weight catchments equally and episodes equally within catchment.

**M1 — 30-day Brier score**

```text
BS30 = mean[(p(30) − y(30))²]
ΔBS30 = mean[BS_direct(30) − BS_dependence(30)]
```

**M2 — 90-day integrated Brier score**

```text
IBS = mean over issues of (1/90) Σ_{h=1}^{90} (p(h) − y(h))²
ΔIBS = mean[IBS_direct − IBS_dependence]
```

Positive differences favor the dependence-augmented model. Incremental dependence value requires **both** differences positive with simultaneous 95% intervals excluding zero.

### 10.2 Skill over climatology

```text
BSS = 1 − IBS_model / IBS_M0
```

This answers a different question from incremental value over M3. Both must be reported.

### 10.3 Related and secondary scores

| Metric | Role |
|---|---|
| CRPS | Related trajectory representation; not independent confirmation |
| Log score | Full discrete outcome including `>90 days` |
| Brier at 14/60/90 days | Secondary horizons |
| Reliability diagram | Calibration |
| Calibration intercept and slope | Calibration |
| Expected calibration error | Calibration summary |
| Brier decomposition | Reliability, resolution, uncertainty |
| Sharpness | Width of predicted probabilities |
| Randomized PIT / survival calibration | Distributional calibration |
| 50/80/90% interval coverage and width | Uncertainty |
| Interval score | Interval quality |
| PR-AUC | Secondary discrimination |
| Hit rate, false-alarm rate, lead time | Decision relevance |
| Tau/theta error, copula GOF | Intermediate diagnostics only |

### 10.4 Why CRPS is not co-primary

For fully observed event times, CRPS is the integral of threshold Brier scores. Presenting CRPS and integrated Brier as independent confirmation double-counts the same evidence.

### 10.5 Uncertainty

- Spatial/calendar block bootstrap, resampling catchments or blocks and calendar periods.
- Retain complete drought episodes within a resampled unit.
- Paired bootstrap for model differences on identical test cases.
- Simultaneous 95% intervals for the two co-primary endpoints.
- Report fold-to-fold and origin-to-origin variation.
- Report effective independent episode counts, not raw daily counts.

### 10.6 Multiplicity

- Co-primary endpoints use simultaneous intervals.
- Secondary horizons and subgroups are exploratory or use a prespecified hierarchical test.
- No subgroup is promoted to a main result after inspection.

### 10.7 Decision thresholds

Operational probability thresholds must be chosen before outer-fold inspection. Report:

- hit rate and false-alarm rate;
- precision and false alarms per true event;
- lead time for detected floods;
- calibration at the chosen threshold;
- sensitivity to threshold choice.

---

## 11. Leakage and optimism attribution

### 11.1 Four distinct components

| Component | Comparison | What it estimates |
|---|---|---|
| Target-response optimism | M7 observed-tau vs M5 predicted-tau | Value of unavailable target dependence |
| Temporal optimism | M8 future-donor/future-feature vs M5/M6 | Value of information unavailable at `t0` |
| Spatial-validation optimism | Random CV vs spatial-block CV | Inflation from spatial autocorrelation |
| Selection optimism | Legacy 152-catchment set vs response-independent cohort | Inflation from outcome-based eligibility |

These are not interchangeable, and their sum is not a single “leakage inflation.”

### 11.2 Attribution rule

All four comparisons must use matched architectures, test cases, and tuning budgets where possible. The M7−M6 difference alone is not a clean leakage estimate because it also includes estimator noise, shrinkage, and architecture differences.

### 11.3 Automated leakage assertions

1. No target streamflow or streamflow-derived target quantity in the pseudo-ungauged feature matrix.
2. Every feature timestamp is `≤ t0` minus documented product latency.
3. No outer test catchment or buffer-zone catchment in the donor pool.
4. Every donor window satisfies `s + 90 ≤ t0`.
5. Donor labels released by `t0`.
6. Cohort eligibility contains no response-derived field.
7. Purge and embargo counts are positive at every origin.
8. M7 and M8 outputs are labelled diagnostic and excluded from operational claims.
9. All preprocessing and calibration objects are fold-fitted.

### 11.4 Feature-availability manifest

A table must list, for every predictor:

- variable name;
- source product;
- native latency;
- issue-time cutoff rule;
- transformation;
- whether it is target-derived;
- permitted model IDs.

---

## 12. Acceptance gates

Numerical tolerances must be frozen before outer-fold inspection. The following structure is mandatory.

| Gate | Requirement | If failed |
|---|---|---|
| G1 Skill | Selected leakage-free model has positive 30-day Brier and 90-day integrated Brier skill over M0 | Report a negative/benchmark result; do not claim useful prediction |
| G2 Calibration | Calibration intercept and slope meet predeclared equivalence margins; reliability error within tolerance; sharpness reported | Recalibrate inside folds or limit claims |
| G3 Dependence value | M6 improves both co-primary scores over M3 on identical predictions with paired simultaneous intervals | Report no demonstrated operational dependence value |
| G4 Leakage | All four optimism components separated; no target/future-informed result supports operational claims | Remove the affected claim |
| G5 Spatial transfer | Positive skill persists across predeclared outer blocks, not only pooled | Restrict to interpolating domains or report failure |
| G6 Temporal transfer | Positive skill persists under causal rolling origins and final-years tests | Do not claim temporal robustness |
| G7 External transfer | Positive skill in non-overlapping external catchments within the predeclared degradation allowance | Remove or narrow external claim |
| G8 Definition robustness | Main conclusion direction stable across prespecified threshold, window, trigger, and sampling sensitivities | Present as definition-dependent |
| G9 Reproducibility | Data manifest, folds, models, predictions, and scores reproduce from the entry point | No publication claim until repaired |

### 12.1 Predeclared numerical choices

To be fixed at approval:

- calibration-in-the-large equivalence margin;
- calibration-slope equivalence margin;
- reliability error tolerance and binning;
- external degradation allowance;
- minimum number of outer folds and origins;
- minimum effective episode count for subgroup reporting.

---

## 13. Potential outcomes and paper framing

These are **scenarios**, not predictions. Each must have a defensible paper.

### Outcome A — Dependence adds calibrated, transferable skill

**Pattern:** M6 > M3 on both co-primary scores; G1, G2, G5, G6, and G7 pass.

**Claim:** Retrospective D2F dependence contains decision-time information that is not captured by attributes, antecedent forcing, season, or persistence, and that transfers across the tested domain.

**Required emphasis:** domain boundaries, calibration, and external validation. Avoid overgeneralizing beyond tested strata.

**Risk:** a reviewer asks whether the gain is operationally meaningful. Mitigate with decision-threshold metrics and interval scores.

---

### Outcome B — Dependence adds skill in-domain but not externally

**Pattern:** M6 > M3 under blocked CV; G3 passes; G7 fails or degrades beyond allowance.

**Claim:** Dependence has conditional value within the development domain but does not transfer to the external sample.

**Framing:** a domain-of-applicability paper with an explicit negative external result.

**Required emphasis:** area of applicability, source-region differences, and why transfer fails.

---

### Outcome C — Dependence adds no skill, but optimism is large

**Pattern:** M6 ≈ M3 or worse; M7 and M8 show large apparent gains; random CV inflates skill.

**Claim:** Much of the apparent value of retrospective D2F dependence is attributable to target, temporal, spatial, or selection optimism; leakage-free dependence adds no demonstrated operational value.

**Framing:** a methodological and negative-result paper. This is publishable if G1, G2, and G4–G9 pass.

**Required emphasis:** the four optimism components and the validation standard.

---

### Outcome D — No model predicts well

**Pattern:** G1 fails for all leakage-free models.

**Claim:** Issue-time flood-onset prediction from target-available predictors is not reliable in this large-sample setting under the tested definitions.

**Framing:** a benchmark and negative-result paper that defines what would be required to succeed.

**Required emphasis:** prevalence, effective sample size, calibration, and definition sensitivity. Do not present a failed model as a framework contribution.

---

### Outcome E — Definitions dominate

**Pattern:** G8 fails; conclusions reverse across plausible thresholds or triggers.

**Claim:** D2F predictability conclusions are definition-dependent.

**Framing:** a definition-sensitivity study anchored in the revised validation design.

---

### 13.1 Outcome-independent requirements

Regardless of outcome, the paper must include:

- the response-independent cohort;
- the leakage audit;
- the causal donor rule;
- the nested spatial-block rolling-origin validation;
- calibration and proper scores;
- the four optimism comparisons;
- a negative or bounded conclusion where warranted.

---

## 14. Threats to validity and mitigations

| Threat | Why it matters | Mitigation |
|---|---|---|
| Target leakage through attributes | Invalidates the ungauged claim | Full 216-attribute provenance audit; exclude or regionalize runoff signatures |
| Target leakage through tau/theta | Inflates similarity skill | M7 diagnostic only; M4–M6 use causal donor information |
| Temporal leakage through donor labels | Uses future information | `s + 90 ≤ t0`; label availability; purge and embargo |
| Spatial leakage through neighbours | Inflates transfer skill | Blocks, buffers, connectivity rules |
| Outcome-selected cohort | Biases occurrence and transfer | Response-independent eligibility; include zero-flood episodes |
| Definition dependence | Conclusions may not be robust | Prespecified threshold, trigger, and window sensitivities |
| Threshold unavailability in ungauged basins | Observed annual-maxima thresholds are not available | Regionalize thresholds or state the abstraction explicitly |
| Regulation confounding | D2F timing differs in regulated basins | Acquire metadata; otherwise restrict or stratify |
| Multiple testing | False subgroup discoveries | Co-primary simultaneous intervals; hierarchical tests for secondary claims |
| Correlated issue times | Overstated precision | Episode clustering; block bootstrap |
| External overlap | Invalid external claim | ID, coordinate, boundary, and signature de-duplication |
| Reanalysis treated as forecast | Overstated operational claim | Latency documentation; hindcast terminology |
| Missing streamflow coded as no-flood | Biased labels | Explicit missing-gap exclusion/censoring rules |
| Model comparison unfairness | Confounded conclusions | Matched learners, cases, tuning, and calibration |

---

## 15. Deliverables

### 15.1 Main-text figures

1. Conceptual design: issue time, information boundary, occurrence–timing decomposition.
2. Cohort and data flow: response-independent attrition, prevalence, zero-flood episodes, external overlap removal.
3. Validation map: outer blocks, buffers, rolling origins, external region.
4. Primary performance: 30-day Brier and 90-day integrated Brier with paired simultaneous uncertainty for M0–M6.
5. Calibration and sharpness: reliability, survival calibration, sharpness for M3 and M6.
6. Optimism attribution: target, temporal, spatial, and selection components.
7. Transfer: spatial, temporal, external, and hydroclimatic domain.
8. Sensitivity: threshold, trigger, window, buffer, record length.

### 15.2 Main-text tables

1. Closest prior art and differentiation.
2. Data sources, availability, units, periods, licences, latencies.
3. Cohort criteria and attrition.
4. Leakage and feature-availability audit.
5. Model ladder and baselines.
6. Fold counts, buffers, origins, episodes, effective sample size.
7. Co-primary and secondary scores with uncertainty.
8. Optimism attribution.
9. Spatial, temporal, external, and subgroup transfer.
10. Gate outcomes and limitations.

### 15.3 Supplement

- Event and issue-time definitions.
- Full sensitivity grid.
- Fold assignments and seeds.
- Predictor dictionary and transformations.
- Copula/survival implementation.
- Censoring diagnostics.
- Full outer-fold metrics.
- External harmonization and de-duplication.
- Reproduction commands and data availability.

---

## 16. Work plan

### Phase 0 — Protocol approval

- Review this document.
- Complete `review_checklist.md`.
- Freeze version 1.0.
- Encode approved values in configuration.

**Exit:** signed protocol; no model fitting yet.

### Phase 1 — Data readiness

- Resolve boundary CRS.
- Obtain dataset licences and source metadata.
- Acquire or decide on regulation status.
- Audit all 216 attributes for streamflow provenance.
- Document forcing latency.
- Build the external de-duplication table.

**Exit:** readiness gates D4–D9 pass or are formally waived.

### Phase 2 — Cohort and issue-time construction

- Apply response-independent eligibility.
- Build forcing-only drought triggers.
- Build trailing severity and antecedent features.
- Build labels, follow-up, and censoring.
- Generate one index issue per episode.
- Run leakage assertions.
- Produce cohort and prevalence audits.

**Exit:** audited issue-time table; Objective 1 completion criteria met.

### Phase 3 — Validation engine and model comparison

- Implement nested spatial-block rolling-origin splits.
- Implement purge, embargo, and buffer logic.
- Fit M0–M6 with fold-local preprocessing and calibration.
- Fit M7 and M8 only as diagnostics.
- Generate predictions and scores.
- Run optimism attribution.
- Freeze the primary result before external testing.

**Exit:** Objective 2 completion criteria met.

### Phase 4 — Transfer

- Run temporal and combined stress tests.
- Lock the model and evaluate the external cohort.
- Run definition, buffer, trigger, and sampling sensitivities.
- Produce domain diagnostics.

**Exit:** Objective 3 completion criteria met.

### Phase 5 — Manuscript and release

- Evaluate G1–G9.
- Draft claims consistent with outcomes.
- Regenerate figures and tables from saved predictions.
- Refresh prior-art searches.
- Create reproducibility package.

**Exit:** submission-ready manuscript and evidence package.

---

## 17. Decisions requiring approval

| ID | Decision | Recommended default | Alternatives | Impact |
|---|---|---|---|---|
| P1 | Primary drought trigger | 90-day standardized `P − PET ≤ −1` for 14 days | SPI, SPEI, soil moisture, regionalized hydrological state | Defines issue schedule and prevalence |
| P2 | Severity window | Trailing 30 days | 14, 60, 90 days | Defines severity predictor |
| P3 | Primary flood threshold | 90th percentile of annual maxima from development period | 60/70/80/95th; POT | Defines event rarity and prevalence |
| P4 | Ungauged threshold handling | Regionalize threshold from donors, evaluate separately | Use observed threshold as abstraction with explicit limitation | Determines realism of the ungauged claim |
| P5 | Primary occurrence horizon | 30 days | 14, 60, 90 days | Defines co-primary metric |
| P6 | Co-primary score pair | 30-day Brier + 90-day integrated Brier | Integrated Brier + CRPS | Defines success and gates |
| P7 | Spatial block definition | Predeclared hydrologic/geographic regions | Attribute clustering, regular grid | Defines transfer test |
| P8 | Buffer rule | Connectivity/correlation-based, one alternative | Fixed distances | Defines donor exclusion |
| P9 | Rolling-origin schedule | Predeclared origins across the period | Single temporal holdout | Defines temporal test |
| P10 | External target | Non-overlapping CAMELS-AUS/BR/CL/GB/LAMAH after screening | CAMELS only | Defines external claim |
| P11 | External degradation allowance | To be fixed at approval | Relative or absolute Brier/CRPS tolerance | Defines G7 |
| P12 | Regulation handling | Acquire metadata; otherwise restrict to documented natural basins | Stratify by proxy; report as limitation | Defines cohort and claim |
| P13 | Calibration margins | To be fixed at approval | Intercept/slope equivalence margins | Defines G2 |
| P14 | Minimum subgroup size | To be fixed at approval | Effective episodes and catchments | Defines reporting limits |

---

## 18. Evidence trail

### 18.1 Prior art

- `05_documents/prior_art_scopus_wos_validation.md`
- `05_documents/prior_art_search.md`
- `03_results/prior-art/`

### 18.2 Data

- `03_results/data-audit/README.md`
- `03_results/data-audit/summary_metrics.csv`
- `03_results/data-audit/hysets_timeseries_files.csv`
- `03_results/data-audit/hysets_attribute_join_audit.csv`
- `03_results/data-audit/hysets_shapefile_audit.csv`
- `03_results/data-audit/hysets_camels_numeric_overlap.csv`
- `03_results/data-audit/hysets_camels_coordinate_overlap.csv`
- `03_results/data-audit/external_source_inventory.csv`
- `03_results/data-audit/provenance.csv`

### 18.3 Legacy design, retained as diagnostic only

- `02_scripts/02_diagnose_d2f.Rmd`
- `02_scripts/05a_knn_gumbel.Rmd`, `05b_knn_clayton.Rmd`, `05c_knn_frank.Rmd`
- `02_scripts/06a_loco_gumbel.Rmd`
- `03_results/step02-d2f/`
- `03_results/step07-gof/`

### 18.4 Project records

- `PROJECT_STATUS.md`
- `RUN_SUMMARY.md`
- `README.md`

---

## Appendix A — Terminology contract

| Situation | Permitted wording |
|---|---|
| Observed/reanalysis forcing through `t0`, no future weather | Issue-time-causal conditional prediction; reanalysis-driven retrospective hindcast |
| Antecedent-state probability only | Conditional flood hazard at the stated lead |
| Genuine archived forecasts issued at `t0` | Forecast verification |
| Real-time observations | Nowcast, only with appropriate state initialization |
| Operational warning | Requires latency checks, deployable thresholds, decision costs, prospective validation |

## Appendix B — One-sentence summary

> This study tests whether retrospective drought–flood dependence has calibrated, transferable value for issue-time flood-onset prediction once target, temporal, spatial, and selection optimism are removed—and reports the domain in which that value holds.
