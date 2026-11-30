# WRR Revision Design: Three Objectives, Data Requirements, and Validation

**Project:** Drought-to-flood (D2F) transition prediction in pseudo-ungauged catchments  
**Prepared:** 2026-11-30  
**Status:** Proposed revised design; not yet executed or scientifically validated  
**Companion evidence:** `05_documents/prior_art_scopus_wos_validation.md`, `05_documents/local_data_assessment.md`, and `03_results/prior-art/`

---

## 1. Decision summary

The paper should not be resubmitted as a copula-regionalization or parameter-prediction study. Copula regionalization, D2F characterization, conditional D2F probability, and ML-based D2F prediction are already established. The current 152-catchment set is selected using observed D2F pairs, dependence significance, and successful copula fitting; it cannot estimate D2F occurrence or establish pseudo-ungauged performance. The hybrid k-NN also uses the target basin's observed Kendall's tau, which is unavailable in a genuinely ungauged basin.

The revised contribution should be a **decision-focused test of the value of retrospective dependence**:

> Do D2F dependence patterns learned from gauged donor catchments provide transferable, target-available probabilistic information about a subsequent hydrological flood in a pseudo-ungauged catchment, and under which hydroclimatic conditions is that information useful?

The three crisp objectives are in Section 3. The estimand, data contract, model comparison, validation, and acceptance gates are specified below so that they can be frozen before revised models are fitted.

### Recommended title direction

**Working title:** *Does retrospective drought–flood dependence improve ungauged flood-onset prediction? A leakage-free spatial–temporal validation study*

**Alternative:** *The conditional value and limits of regionalized drought–flood dependence in ungauged catchments*

Avoid titles containing “novel copula,” “new framework,” “first,” or “operational early-warning system.” The contribution is the tested incremental value, transfer domain, and transparent separation of legitimate hindcast skill from target leakage.

### Claim boundary

- **Main claim if supported:** regionalized dependence adds calibrated, out-of-region issue-time hindcast skill over strong target-available baselines in a stated hydroclimatic domain.
- **Acceptable main result if not supported:** retrospective dependence adds no demonstrated operational value once target leakage, temporal leakage, spatial-validation optimism, and outcome-based selection are addressed; the study establishes the conditions and validation standard needed to test such claims.
- **Not supported by this design:** real-time forecast skill, seven-day weather forecasting, impact forecasting, or validation at genuinely ungauged locations without observed labels.
- **Terminology:** use **hindcast** when predictors are reanalysis or observed forcing available by issue time, **nowcast** for a genuine real-time precursor configuration, and **forecast** only when predictors were actually issued before the event with a documented publication latency.

---

## 2. Novelty that survives the prior-art review

### 2.1 What is not novel

1. Drought-to-flood transitions exist, vary spatially, and are controlled by hydroclimate and regulation.
2. Conditional transition probabilities can be estimated from drought severity, duration, and season.
3. Copulas can characterize D2F dependence and joint risk.
4. Catchment attributes and antecedent meteorological state contain information about subsequent extremes.
5. Copulas and machine learning can be combined for ungauged prediction or dry–wet early warning.
6. Probabilistic D2F forecasting and spatial validation already exist.

These points are supported by the closest-prior-art table in `05_documents/prior_art_scopus_wos_validation.md`, particularly Anderson et al. (2026), Ding et al. (2026), Gu et al. (2026), Yu et al. (2026), Liu et al. (2022), and Samaniego et al. (2010).

### 2.2 The defensible contribution

The remaining contribution is the **joint identification and validation problem**, not the use of a copula:

1. Define an issue-time prediction problem that does not require the future drought end.
2. Build a response-independent pseudo-ungauged cohort and issue schedule, including zero-transition catchments.
3. Prevent target streamflow/streamflow-derived attributes, target tau, target copula parameters, future features, and future donor outcomes from entering operational predictors.
4. Separate the added value of dependence from the value of attributes, antecedent forcing, seasonality, and persistence.
5. Separately quantify target-response, temporal, spatial-validation, and outcome-selection optimism.
6. Validate calibration, sharpness, occurrence, timing, and transfer to spatially separate and non-overlapping external catchments under rolling-origin validation.
7. Identify where transfer works rather than reporting only a pooled average.

### 2.3 Manuscript-ready novelty paragraph

> Rather than introducing another copula regionalization, this study asks whether historical drought–flood dependence contains decision-time information that remains useful when target streamflow is unavailable. Using a response-independent cohort and issue schedule, predictors restricted to information available at the forecast origin, and nested spatial-block rolling-origin validation, we compare a dependence-augmented model with an otherwise matched direct probabilistic model. We isolate optimism from target-derived dependence and temporally or spatially invalid validation, and identify the hydroclimatic conditions under which any incremental gain is calibrated and transferable.

This wording does not assert priority. Repeat the surgical Scopus/WoS searches immediately before submission, and obtain full texts of the closest competitors before finalizing the differentiation.

---

## 3. Exactly three research objectives

### Objective 1 — Construct a leakage-free, decision-relevant prediction problem

**Estimate calibrated issue-time probabilities of hydrological flood onset and timing during accessible drought by constructing a response-independent catchment–issue-time dataset in which drought severity is known only up to the issue time, predictors are available in a pseudo-ungauged configuration, and training outcomes are restricted to information available at the forecast origin.**

- **Cohort:** selected by record length, completeness, predictor availability and provenance, geography, and documented regulation status—not by D2F count, tau significance, copula fit, or occurrence.
- **Issue time:** one predeclared index issue per forcing-defined drought episode, at the first qualifying day after the minimum episode duration, with complete 90-day follow-up; weekly updates are a secondary analysis.
- **Targets:** flood onset during or following the forcing-defined drought, with occurrence by 14/30/60/90 days and an explicit no-flood-by-90-days state.
- **Leakage controls:** no target streamflow or streamflow-derived target attributes, target tau, target copula family/theta/marginals, future drought end, future forcing, or post-issue donor outcomes in operational predictors.
- **Output:** auditable cohort/event/issue-time tables, label and issue-sampling sensitivity analyses, and a feature-availability/provenance manifest.

**Objective 1 succeeds when:** catchments with no subsequent flood remain eligible for prediction; every operational feature is demonstrably available at `t0`; administrative censoring and missing-flow gaps are handled explicitly; and the target is named as conditional flood onset rather than an unobserved literal drought-end-to-flood transition.

### Objective 2 — Test the incremental probabilistic value of regionalized D2F dependence

**Determine whether a dependence-aware model predicts flood occurrence and timing more accurately and with better calibration than strong target-available baselines in held-out catchments, and separately quantify target-response, temporal, spatial-validation, and outcome-selection optimism in conventional D2F regionalization diagnostics.**

- **Primary comparison:** a dependence-augmented probabilistic survival model versus an otherwise matched direct attribute-plus-antecedent-state model with the same learner family, issue cases, and tuning budget.
- **Mandatory baselines:** training-fold seasonal/drought-state climatology, persistence/recent drought state, static attributes only, direct attribute–forcing model, and leakage-free similarity models.
- **Target-informed diagnostic:** observed-target-tau k-NN evaluated only as an intentionally target-informed benchmark; it is not assumed to outperform shrinkage models.
- **Ablations:** dependence versus no dependence, issue-time versus retrospective target, attributes only versus attributes plus dynamics, random versus spatial validation, valid versus future donor outcomes, and the response-independent cohort versus the legacy response-selected set.
- **Output:** co-primary 30-day Brier and 90-day integrated Brier skill differences, calibration and sharpness, separately attributed target/temporal/spatial/selection optimism, and uncertainty across catchments and outer folds.

**Objective 2 succeeds when:** the full comparison is executed on identical outer test cases with fold-local preprocessing and causal donor timing, and the result is reported whether dependence helps, adds no value, or underperforms. A positive parameter-prediction score alone does not satisfy this objective.

### Objective 3 — Establish the spatial, temporal, and hydroclimatic domain of transfer

**Determine the calibration, uncertainty, and hydroclimatic domain over which any dependence-related value transfers under nested spatial-block rolling-origin validation and an untouched external catchment sample.**

- **Primary validation:** whole catchments/geographic or hydrologic blocks held out with a predeclared exclusion buffer, combined with rolling origins that permit only donor outcomes completed before the forecast issue time.
- **Temporal stress test:** a final-years holdout or combined leave-region-and-final-years-out test, with at least 90-day purging and embargo of overlapping drought episodes.
- **External test:** non-overlapping CARAVAN catchments after explicit removal of HYSETS/CAMELS overlap; do not use “CARAVAN” as an external label if the test basins occur in HYSETS.
- **Domain diagnostics:** area of applicability based on training attributes and issue-time states; predeclared snow/rain, arid/humid, hydrological-memory, and regulation strata; leave-climate-region-out sensitivity.
- **Output:** origin- and fold-resolved skill/calibration, external degradation, subgroup intervals, maps, and a concise statement of where prediction is supported and where it is not.

**Objective 3 succeeds when:** spatial, temporal, and external transfer are reported with uncertainty and failure modes, including cases with no positive skill. A single pooled spatial HYSETS score is insufficient.

---

## 4. Pre-specified scientific questions and hypotheses

**Primary question:** Does regionalized retrospective D2F dependence add calibrated, properly scored issue-time information for flood onset in pseudo-ungauged catchments?

- **H1 — Operational gap:** dependence estimated from complete retrospective pairs overstates the information available before drought termination; issue-time models using causal donor histories have less skill than retrospective target-informed benchmarks.
- **H2 — Incremental value:** a leakage-free dependence-augmented model improves 30-day and 90-day integrated Brier scores over the matched direct attribute–forcing baseline in runoff-responsive catchments, but not uniformly across hydroclimates.
- **H3 — Optimism:** target-derived dependence, future donor outcomes, random rather than blocked validation, and outcome-selected cohorts each inflate apparent skill; their effects are separately identifiable under matched comparisons.
- **H4 — Domain:** transfer is strongest in humid/runoff-responsive or seasonally predictable snowmelt regimes and weakest in arid, regulated, or high-memory catchments.

Hypotheses H1–H4 must be frozen before outer-fold results are inspected. H2 is allowed to fail; the paper remains valid if the leakage-free dependence model adds no skill.

---

## 5. Prediction target and estimand

### 5.1 Recommended primary design

Use **issue-time-causal hydrological hindcasts conditional on a forcing-defined drought trigger**. This tests the value of information available before drought termination without claiming to predict future meteorology.

- `t0` = forecast issue time.
- `s(t0)` = drought state known up to and including `t0`, calculated without target streamflow in the pseudo-ungauged configuration.
- `F` = first day observed streamflow exceeds the predeclared hydrological flood threshold after `t0`.
- `T = F - t0`, measured in days.
- `Y_H = I(T <= H)` for `H = 14, 30, 60, 90`.
- **Primary probability estimand:** `P(T <= 30 | x(t0), catchment attributes, causal donor training data)`, with the full 90-day survival distribution estimated jointly.
- **Primary trajectory estimand:** the mean of `P(T <= h | ...)` over `h = 1,...,90`, evaluated with the integrated Brier score.
- **Secondary estimand:** the full discrete-time survival distribution `P(T = h | T >= h, x(t0))`, including the probability of no flood by day 90.

A 30-day occurrence horizon is primary because it gives a clear decision-relevant endpoint; 14/60/90-day horizons are secondary, and the 90-day trajectory is the second co-primary endpoint as specified in Section 9. This resolves the earlier ambiguity between a 14-day and 90-day primary target.

The complete predictive distribution must imply coherent cumulative probabilities across horizons. Independent classifiers for 14/30/60/90 days are not acceptable unless monotonicity is enforced or justified.

### 5.2 Endpoint interpretation and occurrence–timing decomposition

The primary endpoint is **hydrological flood onset during or following a forcing-defined drought**. It is not necessarily a literal hydrological drought-end-to-flood transition: a flood can occur before hydrological drought termination, or drought can terminate without a flood. A composite drought-termination-plus-flood endpoint would require a second event time and a different censoring scheme; it is outside the primary design unless a regionalized hydrological drought state is added.

For interpretation:

```text
P(flood by H) = P(flood within 90 days) * P(T <= H | flood within 90 days).
```

This factorization is a description, not a forecasting model. The preferred implementation is discrete-time survival with an explicit no-event mass, which avoids forcing a flood to occur. A conventional copula fitted only to completed pairs must be paired with an occurrence/no-event model and must not be presented as a complete occurrence-and-timing forecast.

### 5.3 Drought trigger and severity

The pseudo-ungauged configuration must not use observed target streamflow to define the drought trigger. Candidate triggers, frozen before model comparison:

1. SPI/SPEI or a standardized antecedent wetness index based on precipitation/PET;
2. root-zone soil-moisture percentile, if a suitable product is acquired;
3. a regionalized estimate of hydrological drought state learned only from donor catchments.

**Recommended primary trigger:** a 90-day standardized `P - PET` anomaly at or below -1 for 14 consecutive days, with climatology fitted on the development/training period only. This is a concrete default for the protocol, not a claim that it is uniquely optimal; SPI-, soil-moisture-, and regionalized-hydrological-state triggers are mandatory sensitivity analyses.

**Recommended issue rule:** issue one primary prediction at 00 UTC on the first day after 14 consecutive qualifying days, using data through the issue cutoff only. Predict all eligible episodes, including those followed by no flood. Weekly updates within the same episode are secondary and must not be counted as independent events.

Use the primary trigger consistently across catchments. A streamflow-defined drought issue time may be used only as a separate **partially gauged/retrospective benchmark**, clearly labelled and excluded from the ungauged claim. Severity at `t0` must use a trailing 30-day window ending at `t0` in the primary analysis, with 14/60/90-day windows tested as sensitivities; full-event severity that includes future drought development is forbidden in the ungauged model.

### 5.4 Censoring, causal donor histories, and repeated issue times

**Outcome follow-up:**

- Primary analysis: require complete 90-day streamflow follow-up after `t0`; report excluded-window rates by catchment, region, and period.
- A complete window with no flood is a valid negative for `Y(h)` at every `h <= 90` and a right-censored event time beyond 90 days; retain it as an explicit `>90` category.
- Windows with unverifiable streamflow gaps are excluded or handled by a prespecified missing-event rule, never by converting missing flow to `FALSE` as the legacy extractor does.
- Administrative end-of-record cases without a flood are right-censored, not automatically labelled completed no-events. They may enter a prespecified censoring-aware sensitivity analysis with weights fitted inside training folds.
- Count only the first flood after issue and keep drought episodes/outcome windows from being reused as independent observations.

**Causal donor timing:**

- At a test origin `t0`, every training donor issue window `[s, s + 90]` must satisfy `s + 90 <= t0`; its label must also have been available by `t0`.
- Purge at least 90 days and embargo overlapping drought episodes. Spatial exclusion alone is not sufficient: otherwise a model for a 1995 issue could use donor labels from 2015.
- Fit thresholds, drought climatology, preprocessing, model selection, and calibration using only information available at each training origin.

**Repeated issue times:**

- Primary analysis uses one index issue per drought episode.
- Weekly updates are secondary; if used, retain episode clustering and calendar dependence in the uncertainty analysis.
- Report issue-time density, prevalence, effective drought-episode count, catchment count, and follow-up completeness. Thousands of correlated days are not independent observations.

### 5.5 Flood definition

The current configuration uses a drought threshold at the 30th percentile of daily flow, a minimum drought duration of 10 days, a flood threshold at the 40th percentile of annual maxima, and a 90-day window. This is **not** a Q90 flood definition. The threshold is estimated from the full record, missing flows are converted to non-events, and event-level AR(1) prewhitening is aligned by ordinal position rather than preserving original drought–flood pairs. The legacy event engine therefore cannot directly supply the revised labels.

Before fitting revised models:

- freeze a hazard-relevant primary flood definition;
- derive thresholds from a calibration/development period ending before validation begins, and repeat estimation within each training origin where feasible;
- use the **90th percentile of annual maxima** as the recommended primary threshold—approximately a 10-year annual-maxima exceedance level—and describe it explicitly as an annual-maxima quantile, not “Q90 daily flow”;
- test 60th/70th/80th/90th percentiles of annual maxima plus a peaks-over-threshold alternative;
- for genuinely ungauged deployment, regionalize the flood threshold from donors and evaluate threshold prediction separately; observed target thresholds cannot be assumed available;
- report sensitivity of event counts, prevalence, calibration, and skill to threshold, window, and missing-data rules;
- distinguish flood occurrence from flood magnitude; magnitude is not required for the primary target.

---

## 6. Data requirements

### 6.1 Minimum data contract

A dataset is usable only when all of the following are documented and pass automated checks.

| Requirement | Proposed minimum | Reason |
|---|---|---|
| Daily streamflow record | 1981–2016 common period where available | Labels and retrospective evaluation |
| Record completeness | At least 90% of expected days in the analysis period; no gap longer than 30 days without explicit treatment; each primary issue window requires complete 90-day follow-up | Prevents missingness from defining event absence |
| Usable record length | At least 10 complete years | Supports event prevalence and rolling-origin validation |
| Daily forcing | Precipitation, Tmax, Tmin; complete over each label/feature window | Antecedent state and drought trigger |
| Static attributes | Coordinates, area, climate, soil, topography, land cover, geology, and regulation proxies, with streamflow-derived signatures audited | Regionalization, similarity, folds, and strata; baseflow/runoff signatures must be excluded or regionalized before an ungauged claim |
| Boundaries | Verified CRS, valid polygons, unique stable catchment IDs | Spatial blocks, buffers, external de-duplication |
| Units | Explicit discharge, precipitation, temperature, PET, soil-moisture, and area units | Prevents silent conversion errors |
| Time conventions | Daily time zone, calendar basis, and issue-time cutoffs recorded | Prevents feature/label misalignment |
| Provenance | Provider, version, DOI/URL, access date, licence, processing history, and SHA-256 | Reproducibility and data availability |
| External cohort | Non-overlapping catchment IDs with harmonized definitions | Genuine external transfer test |

These are proposed analysis criteria, not claims about the current data. They must be applied and reported before revised modelling.

### 6.2 Required datasets and roles

The user-identified local source tree at `D:/Datasets/Caravan_2025/` already contains HYSETS streamflow, forcing, attributes, boundaries, and candidate external groups. Its 42-column HYSETS files include precipitation, temperature, two PET products, SWE, radiation, pressure, wind, dewpoint, and four ERA5-Land soil-moisture layers. See `05_documents/local_data_assessment.md` and `03_results/data-audit/` for the inventory and QC.

| Dataset | Role | Availability to pseudo-ungauged target | Required status |
|---|---|---|---|
| HYSETS daily streamflow + forcing | Labels/evaluation for streamflow; issue-time predictors for forcing | Streamflow **No**; forcing **Yes** with latency respected | Available locally at `D:/Datasets/Caravan_2025/timeseries/hysets/`; coverage/QC audit required |
| HYSETS/Caravan + HydroATLAS static attributes | Static predictors, similarity, spatial strata | Only after provenance audit | Available locally; exclude/regionalize streamflow-derived signatures such as runoff attributes |
| HYSETS gauge metadata | Coordinates, area, country, names | Yes | Available locally in `attributes_other_hysets.csv` |
| HYSETS basin boundaries | Folds, buffers, maps, overlap checks | Yes | Available locally; `.prj` absent, so CRS must be resolved before metric operations |
| Daily precipitation and Tmax/Tmin | Drought trigger, antecedent wetness, snow/rain state | Yes, with publication latency respected | Included in every local HYSETS CSV |
| PET, radiation, pressure, wind, dewpoint | Atmospheric demand and process features | Yes | Included locally; two PET products available |
| SWE | Snow-regime dynamics and rain-on-snow state | Yes | Included locally as min/mean/max SWE; snowfall/snowmelt may require derivation or another product |
| ERA5-Land soil moisture | Antecedent-state predictor | Yes | Included locally for 0–7, 7–28, 28–100, and 100–289 cm |
| Regulation/reservoir indicators | Eligibility, stratification, confounding control | Yes | Not found as explicit fields in the three local HYSETS attribute tables; acquire externally or restrict claims |
| Non-overlapping external streamflow/forcing/attributes | External labels and predictors | Streamflow withheld from predictors | CAMELS/CAMELS-AUS/CAMELS-BR/CAMELS-CL/CAMELS-GB/LAMAH are available locally; de-duplicate and harmonize |
| Real forecast meteorology | True operational forecast validation | Yes, if actually issued in real time | Optional extension; not required for a clearly labelled hindcast paper |

### 6.3 Source and provenance requirements

For every acquired product, create or update a machine-readable inventory containing:

- provider and product name;
- DOI or stable download URL;
- version/release and access date;
- licence and redistribution terms;
- native and delivered resolution;
- temporal coverage and time zone;
- units and any conversion;
- spatial aggregation method and target CRS;
- publication latency and whether the delivered product is analysis or forecast;
- missing-data conventions and quality flags;
- SHA-256 for each immutable source file;
- catchment-ID mapping and unmatched/duplicate counts.

Do not claim that current streamflow, attributes, and boundaries are verified merely because historical documentation lists them. Locate the actual files, check hashes and dimensions, and resolve the missing CRS before the revised pipeline starts.

### 6.4 External validation is not “HYSETS versus CARAVAN”

CARAVAN contains HYSETS. A valid external test must:

1. construct a candidate external set from non-HYSETS sources;
2. remove exact and near-duplicate catchments using IDs, coordinates, boundaries, and streamflow signatures where appropriate;
3. harmonize attribute definitions and forcing products;
4. apply the identical label, issue-time, and feature-latency rules;
5. freeze the external cohort before inspecting its prediction skill;
6. report source-region differences and area-of-applicability flags.

If no sufficiently large non-overlapping external set can be assembled, Objective 3 is only partially complete and the external-transfer claim must be removed.

### 6.5 Data readiness gates

Do not begin model tuning until all six gates pass:

1. **Identity gate:** every streamflow series, attribute row, boundary, and forcing series maps to one stable catchment ID.
2. **Coverage gate:** date ranges, completeness, units, expected dimensions, and 90-day outcome-window completeness pass.
3. **Latency gate:** each predictor has an issue-time cutoff and documented availability delay; reanalysis is not treated as a forecast.
4. **Leakage gate:** target streamflow, streamflow-derived target attributes, and target-derived quantities are absent from the pseudo-ungauged feature matrix.
5. **Response-independence gate:** no catchment or issue schedule is selected using its D2F outcome, tau, or copula fit.
6. **External-overlap gate:** HYSETS/CAMELS overlap is removed from the external test set.

---

## 7. Model comparison and role of the copula

### 7.1 Prespecified model ladder

| ID | Model | Information allowed | Purpose |
|---|---|---|---|
| M0 | Seasonal/static climatology | Training-fold event rates by season and predeclared region/stratum | Mandatory skill reference |
| M1 | Persistence/recent state | Target-available drought/wetness state at `t0` | Tests whether recent state alone is sufficient |
| M2 | Static attributes only | Catchment attributes | Tests regionalization signal without dynamic state |
| M3 | Direct attribute–forcing model | Static attributes plus antecedent forcing/state, season, climate indices | Strong leakage-free direct baseline |
| M4 | Attribute-only similarity/k-NN | Static attributes and donor training outcomes | Leakage-free similarity baseline |
| M5 | Predicted-dependence similarity | Target tau/dependence predicted from training data; no observed target tau | Operational dependence candidate |
| M6 | Dependence-augmented survival model | M3 predictors plus dependence predicted from causal donor data, or a censoring-aware regional copula–survival implementation | Main dependence-aware candidate |
| M7 | Observed-target-tau hybrid k-NN | Target observed tau and pairs | **Intentionally target-informed diagnostic; not assumed to be an upper bound** |
| M8 | Future-derived-feature/future-donor oracle | Future drought severity/end, future forcing, or donor outcomes unavailable at `t0` | Explicit temporal-leakage demonstration; never an operational result |

M3 and M6 must receive the same issue-time cases, predictor matrix except for the dependence augmentation, learner family, preprocessing, tuning budget, and calibration treatment. Use the same flexible discrete-time survival or distributional learner for the decisive comparison rather than comparing a simplistic classifier with a highly tuned copula model. The cleanest incremental-value test adds predicted regional dependence as a feature to M3; a separate censoring-aware copula–survival implementation is a methodological sensitivity, not a prerequisite for identifying added predictive information.

### 7.2 Dependence-aware model requirements

The dependence contribution can be implemented in two prespecified ways:

1. **Primary incremental-information test:** predict dependence from causal donor histories and add it to the otherwise identical M3 survival model.
2. **Methodological sensitivity:** fit a censoring-aware regional copula–survival model, regionalizing dependence/tau and uncertainty, family probabilities or a justified fixed-family assumption, severity/timing marginals or pooled survival, and donor/spatial uncertainty.

Donor dependence estimation must account for right-censored episodes. If a conventional copula is fitted only to completed events, pair it with a separately estimated occurrence model and do not describe it as a complete occurrence-and-timing forecast.

Do not feed the target's observed tau, theta, family, marginals, AIC/BIC, or goodness-of-fit into M4–M6. Model selection and calibration must be repeated within each inner training fold using only causal donor information.

The copula is a candidate component, not a required winner. If M3 matches or exceeds M6 on proper scores and calibration, report that result directly.

### 7.3 Hyperparameter and feature governance

Freeze before the outer evaluation:

- candidate predictor families and transformations;
- regularization/model complexity ranges;
- tuning metric and tie-breaking rule;
- inner-fold count and seeds;
- calibration method;
- family-selection rule;
- missing-data and extrapolation fallback rules.

Imputation, scaling, PCA, feature selection, threshold estimation, model fitting, and probability calibration must all be fitted inside the relevant training data. Save fold membership and fitted preprocessing objects for audit.

---

## 8. Validation study

### 8.1 Unit of inference and common test set

The unit of prediction is the **catchment–issue time**. Inference must respect clustering by catchment and drought episode. Every main model is evaluated on the same outer-fold predictions; report missing predictions and fallback use rather than silently dropping difficult catchments.

Primary evaluation sample:

- all response-independent eligible catchments;
- one prespecified index issue per eligible forcing-defined drought episode with complete 90-day follow-up;
- primary 30-day occurrence and 90-day trajectory outputs; 14/60-day outputs secondary;
- no exclusion based on whether a flood occurs or whether a copula can be fitted.

The legacy 152-catchment set may be used only for a separately labelled retrospective dependence diagnostic. It is not the main occurrence or transfer sample.

### 8.2 Nested spatial-block rolling-origin validation — primary validation

**Outer spatial folds:** predeclared geographic/hydrologic blocks or leave-region-out partitions, fixed before fitting. Blocks must have a hydrological or correlation-based justification and must not be chosen using D2F outcomes.

**Outer temporal origins:** at each origin, hold out whole catchments/blocks for subsequent issue times. Training donors are restricted to issue windows with `s + 90 <= t0` and labels available by `t0`.

**Exclusion buffer:** remove donor/training catchments within a predeclared connectivity/correlation distance of each outer test catchment. Report buffer construction, distance distribution, and donor counts retained. Test sensitivity to at least one alternative buffer.

**Inner folds:** spatial blocks within the causal outer-training period for feature selection, hyperparameters, family choice, and calibration. Inner training must also respect issue-time causality and purging.

**Repeats:** the primary block partition and rolling origins are fixed in advance. Alternative block sizes/buffers/seeds are sensitivity analyses, not independent replications or a search for favorable results.

**Purge/embargo:** remove at least 90 days of donor outcomes before the test origin and embargo overlapping drought episodes. Every issue window is predicted once.

**Nested structure:**

```text
Outer temporal origin t0 + outer spatial holdout
  -> eligible donor catchments outside test blocks/buffers
  -> donor issue windows completed by t0
     -> inner spatial tuning/calibration using past information only
        -> fit preprocessing + model + calibration
     -> refit on all eligible outer-training donors
  -> predict held-out catchments at issue time
  -> score and retain origin/fold-specific predictions
```

Random CV and spatial CV without temporal causality may be reported only as diagnostics of optimism. Neither is the headline validation. Attribute clustering is a sensitivity design, not a substitute for geographic/hydrologic blocks.

### 8.3 Temporal and combined transfer

Rolling origins are part of the primary design, not an optional add-on.

1. **Rolling-origin hindcast:** at each origin, train only on donor outcomes complete before the origin and test later issues; report performance by origin and the most recent period.
2. **Temporal holdout:** a fixed early-development/late-test split, or the reverse as a sensitivity analysis.
3. **Combined spatial–temporal stress test:** leave a region and the final years out simultaneously where sample size permits.
4. **Concept drift:** compare calibration and skill across periods without refitting on the test period.

These tests measure issue-time-causal hindcast transfer, not real-time meteorological forecast skill, unless predictor availability and actual forecast issuance are independently documented.

### 8.4 External cross-dataset validation

- Develop and tune only on HYSETS training folds/origins.
- Lock the model and preprocessing before external evaluation; external forecast origins must not precede the development training cutoff.
- Test on non-overlapping CARAVAN catchments with identical definitions and causal donor histories.
- Report area-of-applicability flags, external prevalence differences, calibration, sharpness, Brier skill, and subgroup performance.
- Predeclare an acceptable external degradation rule; do not select the rule after seeing external results.
- Describe this as cross-dataset basin transfer. Shared ERA5 forcing or other common products mean it is not independent meteorological validation.

If the external set is outside the training domain, report both all-external results and an in-domain sensitivity subset. Do not conceal extrapolation failures.

### 8.5 Hydroclimatic domain of transfer

Define strata before outer-fold scoring using attributes/forcing only:

- snow-dominated versus rain-dominated;
- arid versus humid;
- low versus high baseflow/hydrological memory, using regionalized predictors rather than unavailable target flow signatures;
- natural/minimally regulated versus regulated or unknown;
- predeclared climate regions for leave-climate-region-out sensitivity.

Compute the area of applicability from the training distribution of both static attributes and issue-time states, and flag extrapolating test catchments.

Report skill and calibration by stratum with catchment-bootstrap intervals. Treat subgroup findings as secondary unless a multiplicity-aware hierarchical test is prespecified. Use predeclared leave-region-out tests and these strata to define the domain of supported transfer; do not select a favorable subgroup after seeing scores.

---

## 9. Metrics and calibration

### 9.1 Co-primary metrics

Weight catchments equally and drought episodes equally within catchment. For issue `(i,e)`, define `p(h)` as the predicted probability of flood by lead `h` and `y(h)` as the observed indicator.

1. **30-day Brier score**, measuring early occurrence:

```text
BS_30 = mean over (i,e) of (p(30) - y(30))^2
Delta_BS30 = mean[BS(p_direct(30), y(30)) - BS(p_dependence(30), y(30))]
```

2. **90-day integrated Brier score**, measuring the occurrence-and-timing trajectory:

```text
IBS = mean over (i,e) of (1/90) * sum over h=1,...,90 of (p(h) - y(h))^2
Delta_IBS = mean[IBS_direct - IBS_dependence]
BSS = 1 - IBS_model / IBS_reference
```

Positive `Delta_BS30` and `Delta_IBS` favor the dependence-augmented model. Claim incremental dependence value only when both are positive with simultaneous 95% uncertainty intervals from the prespecified spatial/calendar block bootstrap. Skill over M0 climatology is a separate question from incremental value over M3.

For fully observed event time, CRPS is mathematically the integral of threshold Brier scores and is therefore not independent co-primary confirmation. Report CRPS as an alternative representation or secondary score. With censoring, use a discrete-time survival formulation and a prespecified censoring treatment; if inverse-probability-of-censoring weighting is used, estimate weights from training data only, verify positivity, and report sensitivity. Do not assign an arbitrary finite time to unobserved floods.

### 9.2 Required secondary metrics

- Brier score and skill at 14/60/90 days;
- CRPS and skill relative to M0, as a related trajectory representation;
- log score for the full discrete outcome, including no flood by day 90;
- reliability diagrams and calibration intercept/slope;
- Brier decomposition: reliability, resolution, uncertainty;
- expected calibration error and sharpness;
- randomized PIT or survival-distribution calibration diagnostics;
- 50/80/90% interval coverage and width;
- interval score;
- PR-AUC for occurrence, as a secondary discrimination measure;
- median time error only as a deterministic summary, not a primary score;
- false-alarm rate, hit rate, and lead time at prespecified probability thresholds;
- tau/theta prediction error and copula goodness-of-fit as intermediate diagnostics only.

### 9.3 Aggregation and uncertainty

- Save one row per catchment–issue time–horizon–model, plus the full predictive survival distribution where applicable.
- Report pooled scores and the distribution across catchments, drought episodes, temporal origins, and outer folds.
- Use a **spatial/calendar block bootstrap**, resampling catchments or geographic blocks and calendar periods while retaining complete drought episodes, for confidence intervals on skill differences.
- Use paired bootstrap/model-comparison intervals for M3 versus M6 and all leakage comparisons on identical test cases; construct simultaneous 95% intervals for the two co-primary endpoints.
- Use episode-aware or cluster-robust uncertainty for secondary weekly-update analyses.
- Report effective independent episode counts, catchment counts, origins, fold counts, and a prospective precision assessment based on expected event prevalence.
- Control multiplicity for secondary horizons/subgroups or label them exploratory.

### 9.4 Operational decision metrics

Probability thresholds must be chosen for operational relevance before looking at outer-fold performance. Report:

- hit rate and false-alarm rate;
- precision and number of false alarms per true transition;
- lead time for detected floods;
- predicted probability calibration at the chosen threshold;
- sensitivity to threshold choice.

Do not choose thresholds to maximize outer-fold results and then present the same folds as validation.

---

## 10. Leakage audit

“Response-independent” applies to cohort eligibility and issue scheduling. “Target-available” applies to the pseudo-ungauged feature set. “Issue-time-available” additionally requires that features, donor labels, thresholds, and preprocessing respect temporal release cutoffs. The following manifest must be produced and included in the methods or supplement.

| Quantity | Available in pseudo-ungauged target at `t0`? | Permitted use | Audit rule |
|---|---:|---|---|
| Static catchment attributes | Only after provenance audit | Predictor | Streamflow-derived signatures must be excluded or regionalized; training-fold transformations only |
| Meteorological forcing up to `t0` | Yes | Predictor | Enforce timestamp and publication latency |
| Soil moisture/reanalysis up to `t0` | Yes | Predictor | Respect release delay and version |
| Climate indices available at `t0` | Yes | Predictor | No future seasonal values |
| Target streamflow after `t0` | No | Label only | Must be absent from feature matrix |
| Target streamflow before `t0` | No in pseudo-ungauged setup | Separate partially gauged benchmark only | Must not enter M0–M6 |
| Target drought trigger/severity from streamflow | No | Separate benchmark only | Meteorological/regionalized trigger required for main claim |
| Target D2F pairs | No | Evaluation/legacy diagnostic only | Forbidden predictor |
| Target Kendall's tau | No | M7 diagnostic only | Forbidden in M4–M6 |
| Target copula family/theta/marginals/AIC/GOF | No | Diagnostic only | Forbidden in M4–M6 |
| Future drought end/severity | No | Forbidden | Timestamp assertion |
| Future forcing | No | Forbidden unless issued as a genuine forecast | Timestamp/latency assertion |
| Donor labels | Yes, only if complete and released before `t0` | Fit regional relationships | Test basin/region excluded; require `s + 90 <= t0` |
| Imputation/scaling/PCA/feature selection | Derived | Fit within training folds | Persist fold-fitted objects |
| Hyperparameters and calibration | Derived | Fit within inner folds | No outer-fold tuning |

### 10.1 Automated leakage tests

1. Assert that pseudo-ungauged feature columns contain no target streamflow or streamflow-derived target quantities.
2. Assert feature timestamps are `<= t0` minus product latency.
3. Assert outer test catchments and buffer zones are absent from donor pools.
4. Assert every training donor window satisfies `s + 90 <= t0` and its label was released by `t0`; assert purge/embargo rules.
5. Assert cohort eligibility and issue scheduling contain no response-derived fields.
6. Refit M7 only for the explicit target-informed diagnostic and label every output accordingly; do not call it a guaranteed upper bound.
7. Compare random versus spatial validation to estimate spatial-validation optimism.
8. Compare causal versus future donor outcomes to estimate temporal leakage.
9. Compare issue-time versus retrospective targets to estimate the operational gap.
10. Compare the response-independent cohort with the legacy response-selected cohort to estimate outcome-selection optimism, while recognizing that event populations differ.

Attribute these effects separately under matched architectures and test cases. The M7–M6 score difference alone is not a clean estimate of leakage inflation because it also includes estimator noise, shrinkage, and architecture differences.

---

## 11. Prespecified acceptance and interpretation gates

Freeze numerical tolerances before fitting revised models. At minimum, predeclare calibration-in-the-large and slope equivalence margins, reliability-bin definitions/weights, and the external degradation allowance. The following logic is mandatory even if exact thresholds are refined during protocol finalization.

| Gate | Requirement | Interpretation if failed |
|---|---|---|
| G1 — Skill | The selected leakage-free candidate has positive 30-day Brier and 90-day integrated Brier skill over M0, with spatial/calendar block-bootstrap uncertainty | Do not claim useful prediction; report a negative result |
| G2 — Calibration | Calibration-in-the-large and slope satisfy predeclared equivalence margins; reliability error meets its tolerance; sharpness is reported | Skill may reflect overconfidence; recalibrate inside folds or limit claims |
| G3 — Incremental dependence value | M6 improves both co-primary scores over M3 on identical outer predictions, with paired simultaneous 95% intervals | Report that retrospective dependence adds no demonstrated operational value |
| G4 — Leakage | Target-, temporal-, spatial-, and selection-optimism diagnostics are separated; no M7/M8 result supports operational claims | Any main result relying on target/future information is invalid |
| G5 — Spatial transfer | Positive skill persists across predeclared outer spatial blocks/origins, not only pooled results | Restrict the claim to interpolating domains or report failure |
| G6 — Temporal transfer | Positive skill persists under causal rolling-origin and final-years tests with purging | Do not claim temporal robustness |
| G7 — External transfer | Positive skill in non-overlapping external catchments within the predeclared degradation allowance | Remove or narrow the external/general transfer claim |
| G8 — Definition robustness | Direction of the main conclusion is stable across prespecified threshold/window/trigger/sampling sensitivities | Present the conclusion as definition-dependent |
| G9 — Reproducibility | Data manifest, frozen splits, fold models, predictions, and scores reproduce from the entry point | No publication claim until repaired |

A paper can satisfy the WRR validation standard with a rigorous negative G3 result if G1, G2, and G4–G9 are met and the study is framed as resolving the value of retrospective dependence rather than introducing a successful system. If G1 fails, the paper must be framed as a validation/negative-result study rather than a successful prediction method.

---

## 12. Minimum evidence package for WRR

### Main-text figures

1. **Conceptual figure:** issue-time target, information boundary, occurrence–timing decomposition, and pseudo-ungauged setup.
2. **Cohort and data figure:** response-independent catchment flow diagram, event prevalence, zero-transition catchments, and external overlap removal.
3. **Validation design map:** outer spatial blocks, buffers, inner folds, and external test region.
4. **Primary performance figure:** 30-day Brier and 90-day integrated Brier skill with paired simultaneous uncertainty for M0–M6; CRPS shown as a related secondary representation.
5. **Calibration figure:** reliability, PIT/survival calibration, and sharpness for M3 and M6.
6. **Leakage/optimism figure:** M3/M5/M6 versus M7, causal versus future donor outcomes, and random versus spatial-block validation, with each effect labelled separately.
7. **Transfer figure:** spatial/temporal/external skill and hydroclimatic domain map.
8. **Sensitivity figure:** threshold, window, trigger, buffer, and record-length sensitivity.

### Main-text tables

1. Closest prior art and precise differentiation.
2. Data sources, availability, units, periods, licences, and latencies.
3. Response-independent cohort criteria and attrition.
4. Leakage/feature-availability audit.
5. Prespecified model ladder and baselines.
6. Fold counts, buffer sizes, event counts, and effective sample sizes.
7. Co-primary and secondary scores with uncertainty.
8. Ablation/leakage-inflation results.
9. Spatial, temporal, external, and subgroup transfer.
10. Acceptance-gate outcomes and limitations.

### Supplement

- Complete event and issue-time definitions.
- Full sensitivity grid.
- All fold assignments and seeds.
- Predictor dictionary and preprocessing.
- Copula/survival implementation details.
- Censoring diagnostics.
- Full outer-fold metrics.
- External harmonization and de-duplication.
- Code/data availability and reproduction commands.

---

## 13. Feasibility and phased execution

### Phase A — Protocol and provenance (before modelling)

1. Approve the three objectives, estimand, issue trigger, horizons, and hypotheses.
2. Locate and verify current streamflow, attributes, and boundaries.
3. Acquire required HYSETS forcing and document units/latency.
4. Resolve regulation indicators and the boundary CRS.
5. Freeze cohort criteria, external de-duplication, folds, metrics, and gates.
6. Publish an internal timestamped protocol or preregistration.

### Phase B — Response-independent data construction

1. Build the eligible catchment inventory, including zero-transition catchments.
2. Construct target-available drought triggers and antecedent features.
3. Construct hydrological labels and censoring.
4. Generate issue-time rows and purge rules.
5. Run identity, coverage, latency, leakage, and response-independence gates.
6. Produce cohort/event/prevalence audits.

### Phase C — Nested validation and model comparison

1. Implement the common outer/inner split engine.
2. Fit M0–M6 with identical fold-local preprocessing and tuning.
3. Fit M7 only as a leaky diagnostic.
4. Generate predictions and co-primary/secondary scores.
5. Run paired leakage and ablation comparisons.
6. Freeze the primary result before external testing.

### Phase D — Transfer and manuscript

1. Run temporal and combined transfer tests.
2. Lock the model and evaluate the external cohort.
3. Run definition/buffer/trigger sensitivities and subgroup diagnostics.
4. Evaluate G1–G9 and draft claims accordingly.
5. Regenerate all figures/tables from saved predictions.
6. Rerun prior-art surgical queries and verify competitor full texts.

### Scope decisions

- **Minimum viable WRR revision:** HYSETS issue-time-causal hindcast, HYSETS forcing, nested spatial-block rolling-origin validation, leakage audit, and a genuine non-overlapping external set.
- **Stronger extension:** ERA5-Land/GLEAM soil moisture and/or genuine forecast meteorology.
- **Not required:** more target streamflow solely to enlarge the legacy 152-basin set.

---

## 14. Immediate blockers and next action

The user has identified the local source tree at `D:/Datasets/Caravan_2025/`, and the read-only audit confirms 12,162 HYSETS time-series files with forcing, three HYSETS attribute tables, boundaries, and six non-HYSETS source groups. The project tree still lacks the documented `01_data/` directory, the active WRR review/decision documents, and the submitted manuscript; the historical 1,688-catchment processed matrix is not currently available. Use the local per-gauge source files for revised preparation, and restore the manuscript/review records separately.

The protocol recommends concrete defaults for the primary trigger, issue rule, severity window, horizons, and validation structure, but these remain proposed until approved and encoded in configuration. Phase A must also freeze numerical calibration margins, spatial block definitions/buffers, rolling origins, and the external degradation allowance before any revised model is fitted.

**Single next action:** complete the local-source audit, resolve the HYSETS CRS and regulation/licence metadata, then encode the approved estimand, trigger, issue rule, cohort criteria, causal donor cutoffs, and spatial-block rolling-origin plan in the executable configuration before any scientific rerun.

### 14.1 Terminology contract for the revised manuscript

| Inputs and claim | Permitted wording |
|---|---|
| Observed/reanalysis meteorology through `t0`; no future weather prediction | **Issue-time-causal conditional prediction** or **reanalysis-driven retrospective hindcast**; state explicitly that future meteorology is not predicted |
| Seven-day probability based only on antecedent state | **Conditional flood hazard at seven-day lead**, not meteorological nowcasting |
| Fourteen- to ninety-day probability without forecast meteorology | **Antecedent-state conditional prediction** or **hindcast**; avoid “subseasonal forecast skill” |
| Archived lead-matched numerical ensembles issued at `t0` with correct latency | **Short-range/subseasonal forecast verification** |
| Real-time precursor system | **Nowcast** only with appropriate current observations/state initialization |
| Operational early-warning claim | Requires real-time latency checks, a regionalized flood-threshold model, decision-relevant thresholds/costs, and preferably prospective validation |

Real forecast meteorology is required to claim skill from predicting future rain/snow or to verify genuine 7–90-day meteorological–hydrological forecasting. It is not required for the narrower question of whether regionalized retrospective dependence improves probabilities conditional on information already available at issue time.

---

## 15. Claims checklist for the revised manuscript

The manuscript is ready for WRR resubmission only when every applicable item is true:

- [ ] The contribution is framed as incremental dependence value and validated transfer, not as a novel copula.
- [ ] Exactly three objectives are stated consistently in the abstract, introduction, methods, and conclusions.
- [ ] Cohort eligibility and issue scheduling are independent of D2F outcomes and include zero-transition catchments.
- [ ] The issue time does not use future drought termination or future target information.
- [ ] Target streamflow and streamflow-derived target attributes are confined to labels/evaluation in the pseudo-ungauged analysis.
- [ ] Target tau/theta/family/marginals are absent from operational models.
- [ ] All preprocessing, tuning, family choice, thresholds, and calibration are nested within causal training folds.
- [ ] Donor labels are complete before the forecast origin; spatial buffers and temporal purging are predeclared and documented.
- [ ] Co-primary metrics are 30-day Brier and 90-day integrated Brier; CRPS is not presented as independent confirmation.
- [ ] Calibration, sharpness, simultaneous uncertainty, and paired model comparisons are reported.
- [ ] The observed-target-tau model is labelled as a target-informed diagnostic, not a guaranteed upper bound or operational result.
- [ ] Parameter error and copula goodness-of-fit are not presented as flood-prediction skill.
- [ ] Temporal and genuinely non-overlapping external transfer are tested.
- [ ] Hydroclimatic failure domains and extrapolation are reported.
- [ ] Real forecast data are not claimed when the study uses reanalysis/observed forcing.
- [ ] All counts, figures, and tables regenerate from saved inputs and predictions.
- [ ] Closest competitors are cited and the surgical novelty searches are refreshed before submission.
