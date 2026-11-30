# Prior Art Search and Novelty Assessment

**Project:** Drought-to-flood (D2F) transition prediction and copula regionalization  
**Prepared:** 2026-11-30  
**Search window:** 2000-01-01 to 2026-11-30  
**Primary index:** OpenAlex (open scholarly index)  
**Verification:** Crossref DOI metadata  
**Status:** Structured prior-art search, not a PRISMA systematic review

> **2026-11-30 subscription and design update:** Direct Scopus and Web of Science access subsequently succeeded through the institutional IP session. The subscription search confirms the verdict below and adds major constraints: Ding et al. (2026) on antecedent drought development and subsequent extreme precipitation; Gu et al. (2026) on meteorological-to-hydrological D2F propagation in 1,034 catchments; Yu et al. (2026) on vine-copula dry–wet indexing plus XGBoost early warning; and Yan et al. (2025) / Fu et al. (2026) on rarity-based and nonstationary copula D2F analysis. See `05_documents/prior_art_scopus_wos_validation.md` for exact counts and `05_documents/wrr_revision_design.md` for the authoritative three-objective protocol, data contract, causal rolling-origin validation, and co-primary metrics. Statements in this older memo about unavailable Scopus/WoS access, provisional target choices, and diagnostic “upper bounds” are superseded.

---

## 0. Executive verdict

The copula is not the novelty. Copula-based dependence modelling, copula-based dissimilarity, and copula regionalization all predate this project by more than a decade. D2F characterization is also no longer open ground: the 2024–2026 literature has established occurrence, seasonality, drivers, definition sensitivity, and global patterns.

The remaining white space is narrower and more demanding:

> **No study found here tests whether retrospective D2F dependence adds target-available, out-of-sample probabilistic forecast skill for hydrological flood onset in pseudo-ungauged catchments beyond antecedent drought development and catchment attributes, using nested spatial validation, event-level proper scores, a target-leakage audit, and external cross-dataset validation.**

That combination — not the copula — is the defensible contribution. It also directly answers the WRR rejection.

Three consequences follow:

1. **Do not frame the paper as “a copula regionalization framework for D2F.”** That framing is now incremental and invites the same objections.
2. **Do not use the 152-basin suitable set as the main evaluation.** It is selected on the response (observed D2F pairs and significant dependence), so it cannot represent ungauged basins and cannot estimate flood occurrence.
3. **Validation is the contribution.** The paper must predict the decision variable — flood occurrence and timing at a forecast issue time — and score it probabilistically under nested spatial cross-validation. Regionalized copula parameters are an intermediate diagnostic, not the final result.

---

## 1. Questions guiding the search

| ID | Question | Why it matters |
|---|---|---|
| Q1 | What is already established about D2F occurrence, timing, and drivers? | Defines what cannot be claimed as new |
| Q2 | Has D2F dependence been regionalized to ungauged basins? | Tests the core methodological claim |
| Q3 | Has anyone predicted D2F occurrence and timing end-to-end with target-available data? | Tests operational novelty |
| Q4 | What validation is now expected for probabilistic hydrologic prediction? | Defines the acceptance bar |
| Q5 | What can be done with HYSETS + CARAVAN without new data collection? | Keeps the design feasible |

---

## 2. Search protocol

### 2.1 Databases and access

The initial OpenAlex run was later supplemented by direct Scopus and Web of Science searches on 2026-11-30. Institutional IP access worked: Scopus was available directly and Web of Science identified Pandit Deendayal Petroleum University. Eighteen broad queries and five surgical novelty queries were run in both databases. Exact strings, counts, and audit-safe record tables are in `03_results/prior-art/subscription_*.csv`; the synthesis is in `05_documents/prior_art_scopus_wos_validation.md`.

OpenAlex remains useful for open metadata and citation context. Crossref was used to verify DOI metadata for the curated shortlist.

### 2.2 Query design

Each query was run as a title-and-abstract search from 2000 onward, in two rankings:

- top 200 by relevance;
- top 100 by citation count.

This protects against missing seminal papers that relevance ranking pushes below the cut.

| Category | Queries | Purpose |
|---|---:|---|
| D2F | 14 | D2F, DFAA, dry–wet transition, compound/consecutive events |
| COPULA | 8 | Copula dependence, joint probability, regionalization, ungauged |
| PUB | 6 | Prediction in ungauged basins, similarity, donor basins, ML |
| EWS | 5 | Drought early warning, forecasting, SPI/SPEI, soil moisture |
| VALID | 6 | Spatial CV, transferability, leakage, proper scoring, CRPS |
| DATA | 3 | HYSETS, CARAVAN, CAMELS |
| **Total** | **42** | |

### 2.3 Retrieval and screening

| Stage | Count |
|---|---:|
| Query retrievals (42 queries × 2 rankings) | 84 |
| Successful retrievals | 81 |
| Records before de-duplication | 6,907 |
| Unique records after DOI/OpenAlex de-duplication | 3,581 |
| Records passing title/abstract relevance screen | 1,850 |
| Records manually curated for this brief | ~45 |

Three retrievals failed because of API rate limiting (`HYSETS` citation-ranked, and two `CAMELS` queries). The dataset papers were added and verified separately, so this does not affect the conclusions.

The screened literature is growing rapidly: the core set contains roughly 40–80 records per year from 2012–2020, 165 in 2023, 144 in 2024, 263 in 2025, and 402 in 2026 (partial year). This is not a mature niche; it is a crowding one. The novelty window is narrow.

The core screen required a record to address at least one of:

- drought **and** flood **and** a transition/alternation/compound/consecutive concept;
- copula **and** (ungauged or regionalization);
- ungauged **and** (prediction, streamflow, flood, or regionalization);
- drought **and** (early warning, forecast, or prediction).

This is deliberately broad. It produces a large candidate pool, which was then reduced manually to the papers that actually change the novelty position.

### 2.4 Inclusion and exclusion

**Included:**

- peer-reviewed journal articles, reviews, and authoritative dataset papers;
- preprints only where they are directly relevant and clearly labelled;
- English-language literature;
- studies of D2F/DFAA occurrence, definition, drivers, prediction, or validation;
- studies of copula regionalization or PUB that define the methodological baseline.

**Excluded:**

- single-event media reports and non-scientific impact narratives;
- agronomic/ecotoxicological DFAA studies with no hydrological prediction component;
- papers where “drought” and “flood” appear only as unrelated background terms;
- unverifiable citations.

### 2.5 Limitations

1. **Subscription coverage is now documented, but not exhaustive.** Scopus/WoS counts are available in the companion memo; CNKI, Google Scholar, and separate Scopus preprint searches remain outstanding.
2. **OpenAlex coverage bias.** Strong for English/DOI-indexed journals; weaker for Chinese-language journals, conference proceedings, books, and some regional DFAA literature.
3. **Title/abstract screening only.** No full-text systematic extraction.
4. **Citation lag.** 2026 papers are under-cited; the recency signal is more informative than citation counts for that year.
5. **Not PRISMA.** This is a structured prior-art search to establish novelty boundaries, not a systematic review with dual screening and risk-of-bias assessment.
6. **One legacy citation could not be verified.** The archived conceptualization cites “Stock et al. (2025), Spatial cross-validation for hydrological regionalization: Methods and benchmarks, *Water Resources Research*, in review.” No record of that paper was found. The verified paper is Stock (2025), *Frontiers in Remote Sensing*, DOI `10.3389/frsen.2025.1531097`. The unverified citation should not be used.

---

## 3. What the literature already establishes

### 3.1 D2F is a real, spatially coherent, and hydrologically driven phenomenon

The foundational characterization is Götte and Brunner (2024, *WRR*). Using daily streamflow for natural and regulated catchments across the contiguous United States (1970–2022), they showed that D2F transition lengths vary strongly in space, that snowmelt is the dominant driver in high-elevation catchments, and that reservoir management reduces short transitions, especially in snow-dominated basins.

Matanó et al. (2024, *ERL*) extended the analysis globally: about 24% of floods in 8,255 catchments were preceded by or occurred during drought; floods during drought were typically smaller, while floods after drought had severity distributions comparable to single floods; and roughly a quarter of D2F events had flood timing shifted by two to three months.

Barendrecht et al. (2024, *WIREs Water*) synthesized global case evidence on D2F interactions and impacts. The 2023 *HESS* multivariate perspective on floods and droughts reframed them as dependent, not separate, extremes.

**Implication:** “D2F transitions exist and vary by hydroclimate” is established. It cannot be the contribution.

### 3.2 D2F definition is itself a research problem

Anderson et al. (2025, *HESS*) tested event-selection methods on eight catchments with documented D2F impacts. They showed that threshold-level methods change the number and timing of detected transitions, that the maximum interval between drought and flood strongly affects detection, and that previously applied methods detected only three of the eight impactful events.

Anderson et al. (2026, *ERL*) went further: using 4,299 European catchments, they replaced uniform thresholds with conditional probabilities of large streamflow swings across severity levels and timescales. Transition likelihood varied coherently in space, was highest for quick transitions (≤14 days) in the Alps, coastal Scandinavia, and the UK, and was low in catchments with strong hydrological memory.

**Implication:** A new D2F paper must justify its event definition and show sensitivity. A single Q30/90-day threshold is not enough. More importantly, the 2026 conditional-probability paper is the closest conceptual competitor for “transition probability” and must be cited and differentiated.

### 3.3 Hydrological models do not necessarily reproduce D2F transitions

Muñoz-Castro et al. (2026, *HESS*) calibrated four conceptual models (GR4J, GR5J, GR6J, TUW) in 63 catchments in Chile and Switzerland. They found that KGE performance does not guarantee good detection of streamflow extremes and transitions; timing skill is decisive; and D2F representation is generally poor, especially in semi-arid and high-mountain catchments.

**Implication:** A statistical regionalization paper cannot assume that good streamflow simulation implies good D2F prediction. D2F-specific validation is required.

### 3.4 DFAA is a large, largely China-focused literature

DFAA (drought–flood abrupt alternation) is the dominant framing in Chinese hydrology. It has:

- many daily indices (SWAP, SDWAI, DFAI, LDFAI, multivariate multiscale indices);
- national and basin-scale characterization;
- CMIP6 projections;
- reviews of identification methods;
- a small but growing prediction literature using CNN-LSTM, SARIMA, or ensemble ML.

Representative studies include Ren et al. (2023) on Huang-Huai-Hai, Tong et al. (2025) on a daily DFAI for mainland China, Chen et al. (2025) on global DFAA patterns and projections, and Wang et al. (2026) on a cascaded CNN-LSTM for the Hanjiang basin.

**Implication:** “We predict DFAA with machine learning” is already published in regional Chinese basins. The differentiator cannot be the ML model alone. It must be the ungauged transfer and the validation design.

### 3.5 Copula regionalization is mature

Copulas have been used for:

- drought severity–duration–frequency analysis;
- joint drought/flood risk;
- flood frequency at confluences and ungauged sites;
- spatial dependence of floods (Fisher copula);
- flow-duration-curve regionalization;
- copula-based dissimilarity for streamflow prediction in ungauged catchments (Samaniego et al., 2010);
- vine-copula agricultural drought prediction.

**Implication:** “We use a copula” and “we regionalize a copula parameter” are not novel. The copula is a modelling device, not the contribution.

### 3.6 PUB and machine learning set a high baseline

The PUB literature has moved from regression-based regionalization to similarity, clustering, and deep learning:

- Kratzert et al. (2019) demonstrated LSTM potential for PUB;
- Klotz et al. (2023, *HESS*) found LSTM clearly outperforming traditional models for continuous streamflow in ungauged basins;
- Nearing et al. (2024, *Nature*) demonstrated global prediction of extreme floods in ungauged watersheds;
- Pool et al. (2021) provided a comparative large-sample assessment of regionalization approaches;
- catchments classification and hydrological similarity remain active.

**Implication:** An ungauged claim must be tested against strong baselines, not only against robust regression. It must also be explicit about what is being predicted: streamflow, flood magnitude, D2F occurrence, or D2F timing are different targets.

### 3.7 Validation standards have tightened

The methodological literature is unambiguous:

- random cross-validation is optimistic for spatially autocorrelated data (Roberts et al., 2017);
- spatial block size is the most consequential choice, and leaving out whole sub-basins is often best (Stock, 2025);
- areas of applicability and extrapolation diagnostics are needed (Meyer & Pebesma, 2021);
- spatial validation often reveals much weaker performance than random validation (Ploton et al., 2020);
- probabilistic forecasts require proper scoring rules (Gneiting & Raftery, 2007), CRPS and reliability (Laio & Tamea, 2007; Hersbach, 2000), and explicit calibration;
- data leakage is a known failure mode in environmental ML (Stock et al., 2023).

**Implication:** The WRR reviewers’ request for probabilistic validation was not optional. It is now the minimum standard.

---

## 4. Closest prior art and precise differentiation

This is the most important table in the document. It separates “related” from “competing.”

| Study | What it does | Data / scale | Validation | Why it is not the proposed paper |
|---|---|---|---|---|
| **Götte & Brunner (2024, WRR)** | Characterizes D2F transition lengths and drivers in natural and regulated catchments | CONUS, 1970–2022, daily streamflow | Descriptive/spatial analysis; driver attribution | No prediction, no ungauged transfer, no copula, no probabilistic forecast |
| **Anderson et al. (2025, HESS)** | Tests how event definitions change D2F detection | 8 impact-documented catchments | Method comparison against known events | A definition/method paper, not a prediction framework |
| **Anderson et al. (2026, ERL)** | Conditional probability of large streamflow swings by severity, duration, season | 4,299 European catchments | Conditional probability curves; spatial patterns | Closest conceptual competitor on “transition probability,” but no ungauged regionalization, no copula, no operational 7/14/21-day forecast |
| **Ding et al. (2026, Nature Communications)** | Antecedent drought development predicts subsequent extreme precipitation | Global; 26 SREX regions | Predictive-information/attribution analysis | Predictor is already known to matter, but target is precipitation rather than hydrological flood onset; no ungauged transfer |
| **Gu et al. (2026, JHRS)** | Meteorological-to-hydrological D2F propagation, delay, and attenuation | 1,034 near-natural catchments | Event matching and attribute associations | Closest catchment-scale competitor, but no issue-time probabilistic forecast or held-out catchment validation |
| **Yu et al. (2026, JHRS)** | Vine-copula dry–wet index plus XGBoost-SHAP early warning | Five stations in Huzhou | Reported classification accuracy | Copula + early warning is already published; no pseudo-ungauged transfer, calibration, or proper scores |
| **Yan et al. (2025, Water Research)** | Rarity-based DFAA identification with reverse distributions/copulas | Anhui; 123 years | Method comparison and characterization | Advanced definition/rarity method, not forecasting |
| **Fu et al. (2026, JHRS)** | Nonstationary GAMLSS–copula DFAA risk and return periods | Pearl River Basin | Stationary/nonstationary risk comparison | Retrospective risk analysis, not forecast validation |
| **Matanó et al. (2024, ERL)** | Global occurrence and severity/timing of compound and consecutive drought–flood events | 8,255 catchments globally | Descriptive statistics | Characterization only; no prediction or regionalization |
| **Muñoz-Castro et al. (2026, HESS)** | Tests how well conceptual hydrological models simulate D2F transitions | 63 catchments, Chile/Switzerland | KGE vs transition detection | Model simulation skill, not statistical ungauged prediction |
| **Liu et al. (2022, J. Hydrol.)** | Probabilistic framework for sequential drought–fluvial identification, probability estimation, and prediction | Framework paper; indexed as a sequential probability approach | Probability estimation/prediction | The indexed record does not indicate a large-sample ungauged regionalization with event-level spatial validation; cite it as the closest probabilistic precursor |
| **Wang et al. (2026, Water)** | Subseasonal ensemble prediction of the 2024 Henan abrupt D2F event | One event; ECMWF S2S reforecasts | Brier skill by stage and lead | Numerical weather prediction of one event; not statistical ungauged regionalization |
| **Wang et al. (2026, JHRS)** | Cascaded CNN-LSTM for DFAA in the Hanjiang basin | Regional Chinese basin; SDWAI index | Balanced accuracy, R² | Regional index prediction; not ungauged, not leakage-audited, not event-level probabilistic |
| **Ren et al. (2023, STOTEN)** | DFAA evolution and projection in Huang-Huai-Hai | Regional China; CMIP scenarios | Index-based projection | Climate projection, not ungauged catchment prediction |
| **Tong et al. (2025, Clim. Dyn.)** | Daily DFAI for mainland China; historical and future patterns | Gridded China; 5 GCMs | Index evaluation | Monitoring/projection, not ungauged prediction |
| **Chen et al. (2025, Innovation Geoscience)** | Global DFAA patterns, drivers, projections | Global; CMIP6 ensemble | Index-based attribution/projection | Global characterization, not catchment-level prediction |
| **Samaniego et al. (2010, WRR)** | Copula-based dissimilarity for streamflow prediction in ungauged catchments | Regional ungauged prediction | Streamflow prediction skill | Copula + ungauged, but target is streamflow, not D2F occurrence/timing |
| **Nearing et al. (2024, Nature)** | Global prediction of extreme floods in ungauged watersheds | Global; LSTM | Flood prediction skill | Flood magnitude/discharge, not D2F transition timing |
| **Kratzert et al. (2019, WRR); Klotz et al. (2023, HESS)** | LSTM-based PUB and large-sample comparison | Large-sample PUB | Streamflow skill | Streamflow prediction, not D2F |
| **Pool et al. (2021, WRR)** | Comparative large-sample regionalization | Large-sample | Regionalization skill | Generic regionalization, not D2F |
| **HYSETS / CARAVAN / CAMELS** | Data infrastructure | Continental/global | Dataset papers | Enabling data, not prior art on D2F prediction |

### 4.1 The two papers that most constrain the novelty claim

**Anderson et al. (2026, ERL)** already estimates transition probability as a function of low-flow severity, duration, and season across thousands of catchments. If the new paper claims “we estimate D2F probability,” that claim is not novel. The new paper must claim something Anderson et al. do not do:

- transfer to **pseudo-ungauged** catchments using only attributes and target-available proxies;
- separate **occurrence** from **timing**;
- produce **lead-time-specific** probabilities (7/14/21/90 days) at an issue time;
- validate with **event-level proper scoring rules** under nested spatial CV;
- quantify the **leakage inflation** from target-derived information.

**Liu et al. (2022, J. Hydrol.)** already proposes a probabilistic framework for sequential drought–fluvial identification, probability estimation, and prediction. The new paper must not present “a probabilistic D2F framework” as new. It must present the **ungauged, target-available, event-level validated** version, and cite Liu et al. as a precursor.

### 4.2 Self-archived prior disclosure

OpenAlex indexes a 2026 Zenodo record:

> Deshmukh, A. *Copula-Based Regionalization Framework for Predicting Drought-to-Flood Transitions in Ungauged Basins.* Zenodo. DOI `10.5281/zenodo.19475041`.

This is the authors’ own record, not a competitor. It should be cited in the new paper, and it constrains any “first” claim. The new paper must be clearly distinguishable from that record: leakage-free design, event-level validation, occurrence + timing, and operational issue-time formulation.

---

## 5. White-space matrix

Legend: ● fully addressed; ◐ partially addressed; ○ not addressed.

| Capability | Götte 2024 | Anderson 2025 | Anderson 2026 | Matanó 2024 | Muñoz-Castro 2026 | Liu 2022 | Wang 2026 (S2S) | Wang 2026 (CNN-LSTM) | Samaniego 2010 | Nearing 2024 | **Proposed** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Hydrological D2F event definition | ● | ● | ● | ● | ● | ● | ◐ | ◐ | ○ | ○ | ● |
| D2F characterization / drivers | ● | ◐ | ● | ● | ◐ | ○ | ◐ | ◐ | ○ | ○ | ◐ |
| Transition probability vs threshold/window | ○ | ◐ | ● | ○ | ○ | ◐ | ◐ | ○ | ○ | ○ | ● |
| Copula dependence for D2F | ○ | ○ | ○ | ○ | ○ | ◐ | ○ | ○ | ◐ | ○ | ● |
| Copula parameter regionalization | ○ | ○ | ○ | ○ | ○ | ○ | ○ | ○ | ● | ○ | ● |
| Ungauged / pseudo-ungauged transfer | ○ | ○ | ○ | ○ | ○ | ○ | ○ | ○ | ● | ● | ● |
| Target-available predictors only | ◐ | ◐ | ◐ | ◐ | ◐ | ◐ | ◐ | ◐ | ◐ | ● | ● |
| Occurrence + timing in one framework | ○ | ○ | ◐ | ○ | ○ | ● | ◐ | ◐ | ○ | ○ | ● |
| Event-level probabilistic validation | ○ | ◐ | ◐ | ○ | ○ | ◐ | ● | ◐ | ○ | ◐ | ● |
| Nested spatial CV / leakage audit | ○ | ○ | ○ | ○ | ○ | ○ | ○ | ○ | ◐ | ◐ | ● |
| Operational 7/14/21-day output | ○ | ○ | ○ | ○ | ○ | ○ | ◐ | ○ | ○ | ◐ | ● |
| Cross-region / cross-dataset transfer | ○ | ○ | ◐ | ● | ◐ | ○ | ○ | ○ | ◐ | ● | ● |

**Reading the matrix:** no row is empty, but no single study covers the right-hand block. The contribution is the integration of target-available prediction, occurrence + timing, ungauged transfer, and event-level validation. That is a methods/validation contribution, not a “new copula” contribution.

---

## 6. Defensible novelty statement

Use this wording, not “first”:

> To our knowledge, no study has jointly (i) predicted D2F occurrence and transition timing at a forecast issue time, (ii) restricted predictors to information available in a pseudo-ungauged catchment, (iii) confined streamflow-derived quantities to label generation, and (iv) evaluated the resulting probabilities with event-level proper scoring rules under nested spatial cross-validation. We further quantify how much apparent regionalization skill is attributable to target leakage in conventional copula-based similarity models.

Why this is defensible:

- It does not claim that copulas are new.
- It does not claim that D2F characterization is new.
- It does not claim that ungauged streamflow prediction is new.
- It claims a specific integration and a specific validation standard.
- It includes a negative/ diagnostic result: the leakage inflation. That is publishable even if the leakage-free model performs worse.

Why “first” is risky:

- The 2026 literature is moving fast.
- OpenAlex is not Scopus/WoS.
- Chinese-language and conference literature may contain a close study.
- The authors’ own Zenodo record already uses similar language.

If a “first” claim is required, run the same queries in Scopus and WoS with institutional access, add CNKI/Google Scholar, and document the search date and strings in the paper.

### 6.1 What is scientifically new, not just validation hygiene

A reviewer could object that “leakage-free validation” is good practice, not a contribution. The paper needs scientific questions that only this design can answer:

1. **Does retrospective D2F dependence translate into forecast skill?**  
   The current framework estimates dependence from complete event pairs. The new framework predicts at an issue time with only past information. The gap between the two is the operational cost of realism.

2. **Is D2F predictability dominated by occurrence or by timing?**  
   Decomposing `P(flood by t) = P(occurrence) × P(timing | occurrence)` shows whether the hard problem is “will a flood follow?” or “when will it follow?”. These have different predictors and different management implications.

3. **How much published regionalization skill is target leakage?**  
   Comparing observed-τ, predicted-τ, and attribute-only HkNN quantifies the inflation directly. This is a methodological result with implications beyond this dataset.

4. **Where is D2F predictable across hydroclimates?**  
   Snowmelt-dominated, arid, and humid catchments have different memory and transition mechanisms. A spatial transfer analysis can identify where the framework works and where it fails, rather than reporting one global average.

These are hypotheses, not just validation steps. State them in the Introduction and test them in the Results.

---

## 7. Direction given the data already available

### 7.1 What is actually in the project

| Data | Current status | Use in the new paper |
|---|---|---|
| HYSETS daily streamflow | Current matrix: 1,688 basins, 1981–2016 | **Labels only**: droughts, floods, D2F pairs, occurrence, timing |
| HYSETS static attributes | `01_data/external/hysets_attributes_caravan.csv`, 216 columns | **Predictors**: climate, soil, topography, land cover, geology, hydrology |
| HYSETS basin boundaries | Shapefile, 1,688 basins | Spatial CV, maps, neighbour buffers |
| CARAVAN attributes + streamflow | User has dataset | Cross-check, cross-dataset transfer, additional basins |
| HYSETS daily forcing | **Not yet in the repository**; available from HYSETS OSF | **Predictors**: precipitation, Tmax, Tmin, SWE, evaporation, snowmelt, radiation |
| Soil moisture / ET | Not in the repository | Optional: ERA5-Land, GLEAM, SMAP |

The 216 static attributes already include aridity, snow fraction, precipitation seasonality, PET, soil water content, land use, geology, and baseflow-related descriptors. That is a strong predictor backbone.

### 7.2 Event inventory in the current processed data

| Quantity | Value |
|---|---:|
| HYSETS basins in the current matrix | 1,688 |
| Basins retained in the submitted “suitable” set | 152 |
| D2F pairs in the full matrix | 21,265 |
| D2F pairs in the 152-basin set | 2,990 |
| Basins with ≥15 D2F pairs | 669 |
| Basins with zero D2F pairs | 149 |
| Droughts in the full matrix | 98,833 |
| Floods in the full matrix | 70,728 |

Two design consequences:

1. **The 152-basin set cannot estimate occurrence.** It excludes basins with no transitions. An occurrence model needs the zero-transition basins, otherwise P(flood) is conditioned on flood having occurred.
2. **The 152-basin set is outcome-selected.** Eligibility depends on observed D2F pairs and significant dependence. For ungauged prediction, the cohort must be defined by predictor availability and record quality, not by the response.

### 7.3 The minimum additional data to collect

**Priority 0 — required for the minimum viable paper**

| Data | Why | Source | Effort |
|---|---|---|---|
| HYSETS daily precipitation, Tmax, Tmin, SWE | SPI/SPEI, snowmelt, antecedent wetness | HYSETS OSF (`osf.io/rpc3w`) | Download + catchment extraction |
| HYSETS/ERA5-Land evaporation, snowmelt, radiation | PET, snowmelt, post-drought recovery | HYSETS ERA5/ERA5-Land files | Download |
| Basin attributes | Static predictors | Already present | None |

**Priority 1 — strongly recommended**

| Data | Why | Source |
|---|---|---|
| ERA5-Land root-zone soil moisture (0–100 cm) | Hydrological drought state; better than precipitation alone | Copernicus CDS |
| ERA5-Land potential evaporation / actual evaporation | Atmospheric demand and recovery | Copernicus CDS |
| GLEAM root-zone soil moisture and ET | Independent satellite-based proxy | GLEAM |
| Reservoir / regulation flags | Confounds D2F timing | Global dam/reservoir datasets |

**Priority 2 — ambitious**

| Data | Why | Source |
|---|---|---|
| SMAP L4 soil moisture (2015+) | Independent satellite validation period | NASA NSIDC |
| True external ungauged basin with observed impacts | Genuine ungauged validation | Field/agency data |
| Dam operation records | Regulated-basin analysis | National agencies |

**What not to collect:** more streamflow. HYSETS and CARAVAN streamflow are sufficient for labels. Adding streamflow does not solve the ungauged problem and may encourage leakage.

### 7.4 What HYSETS forcing gives you

HYSETS provides daily catchment-averaged precipitation, minimum and maximum temperature, and snow water equivalent, plus ERA5/ERA5-Land variables including evaporation, snowmelt, snowfall, radiation, and surface pressure. This is enough to build:

- SPI at 1, 3, 6, 12 months;
- SPEI using Hargreaves or Penman–Monteith PET;
- snowmelt pulses and rain-on-snow indicators;
- antecedent precipitation and wetness indices;
- seasonal anomalies;
- drought recovery proxies.

Soil moisture is the main missing variable. It is useful but not strictly required for a first paper. A precipitation/PET/snowmelt proxy is defensible if validated against streamflow drought severity in gauged basins.

---

## 8. Recommended study design

### 8.1 Reframe the prediction problem at the issue time

The submitted framework defines transition duration from the **end of the drought** to the **first flood**. That is a retrospective event-pair definition. At the moment an operational user needs a forecast, the drought has not necessarily ended, and the flood has not occurred.

The new paper should define:

- `t0` = forecast issue time, e.g., a day during the drought when severity crosses a trigger, or a weekly decision point;
- `S(t0)` = drought severity accumulated up to `t0`;
- `H` = forecast horizon (7, 14, 21, 90 days);
- `Y(t0, H)` = 1 if a flood begins within `H` days after `t0`;
- `D(t0)` = time from `t0` to flood onset, if a flood occurs.

This is a **dynamic hazard** formulation. It is more useful operationally and it removes the retrospective use of drought end. It also makes the occurrence model natural: some drought states at `t0` are followed by floods, many are not.

**This is a substantive contribution.** It is not just a validation fix. It changes the target, the predictors, and the interpretation.

### 8.2 Cohort definition independent of the response

Define the analysis cohort before looking at D2F outcomes:

- adequate streamflow record length and completeness;
- adequate forcing record;
- minimum catchment area and data quality;
- natural or minimally regulated (or stratify by regulation);
- available static attributes.

Do **not** screen on:

- number of D2F pairs;
- significance of Kendall’s tau;
- successful copula fit;
- presence of a flood after a drought.

Those are outcomes. Screening on them creates selection bias and makes the ungauged claim invalid.

### 8.3 Two-stage model

**Stage 1 — occurrence**

```text
P(Y(t0, H) = 1 | drought proxy(t0), static attributes, season)
```

Models: logistic regression with splines, gradient boosting, random forest, Bayesian hierarchical logistic regression. Calibrate probabilities inside training folds.

**Stage 2 — timing, conditional on occurrence**

```text
P(D(t0) ≤ t | Y = 1, drought proxy(t0), static attributes)
```

Two parallel approaches:

- **Copula path:** regionalize `F_S`, `F_D`, family, and `θ`; compute the conditional distribution.
- **Direct path:** survival model, quantile regression, distributional regression, or a multiclass model for 7/14/21/90-day windows.

Compare both. If the direct model is more robust, report that. The copula is not sacred.

**Operational output:**

```text
P(flood by t0 + h) = P(Y = 1) × P(D ≤ h | Y = 1)
```

for `h = 7, 14, 21, 90` days.

### 8.4 Leakage-free regionalization

For a pseudo-ungauged target basin, the model may use only:

- static attributes;
- target-available forcing and drought proxies up to `t0`;
- donor information from training folds only.

It may **not** use:

- target streamflow;
- target D2F pairs;
- target Kendall’s tau;
- target copula family;
- target `θ`;
- target marginals;
- target AIC/BIC;
- future information after `t0`.

If a copula path is retained, regionalize:

- `τ` or `θ` from attributes and proxy statistics (Fisher-z or beta regression);
- family probabilities from attributes (multinomial model);
- `F_S` and `F_D` from donor basins or parametric regional models.

But the direct two-stage model may be the stronger contribution. Test both.

### 8.5 What to do with the current 152-basin result

Use it as a **diagnostic upper bound**, not the main result:

| Model | Target information | Interpretation |
|---|---|---|
| Current HkNN (observed target τ) | Uses target τ | Upper bound; contains leakage |
| Attribute-only HkNN | No target τ | Leakage-free baseline |
| Predicted-τ HkNN | Predicted τ from attributes | Operational candidate |
| Direct two-stage model | No target τ, no target pairs | Main candidate |

Report the drop in skill. If the leakage-free model loses most of its advantage, that is an important finding: the original performance was partly target-driven. Reviewers will respect that more than a inflated result.

---

## 9. Validation protocol

Validation is the most important part of the paper. It should be designed before modelling.

### 9.1 Level 0 — event catalog validation

Test sensitivity to:

| Choice | Values |
|---|---|
| Drought threshold | Q20, Q30, Q40 |
| Minimum drought duration | 7, 10, 14 days |
| Flood threshold | Q90/Q95 of annual maxima; POT; return-period threshold |
| Transition window | 60, 90, 120 days |
| Minimum pair count | 10, 15, 20 |
| Prewhitening | none, AR(1), trend + AR(1) |
| τ significance threshold | 0.05, 0.10, 0.15 |

Report:

- number of droughts, floods, and D2F pairs;
- number of basins retained under each definition;
- Jaccard overlap of events and basins across definitions;
- whether conclusions change.

Cite Anderson et al. (2025) and explain why the chosen definition is impact-relevant, not arbitrary.

### 9.2 Level 1 — leakage audit

Include this table in the paper.

| Input | Available at ungauged target? | Used in model? | Leakage risk |
|---|---|---|---|
| Static attributes | Yes | Yes | None |
| Precipitation, temperature, PET | Yes | Yes | None |
| Snow / SWE / snowmelt | Yes | Yes | None |
| Soil moisture (reanalysis/satellite) | Yes | Yes | None |
| Target streamflow | No | Labels only | Must be excluded from predictors |
| Target τ | No | No | Must be excluded |
| Target event pairs | No | No | Must be excluded |
| Target θ | No | No | Must be excluded |
| Target marginals | No | No | Must be excluded |
| Target AIC/family | No | No | Must be excluded |
| Future data after `t0` | No | No | Must be excluded |
| Donor data | Yes, from training folds | Yes | Must not include test basin |
| Scaling / imputation / PCA | Fitted on training folds | Yes | Must be inside CV |

Also audit:

- hyperparameter tuning inside inner folds only;
- feature selection inside training folds only;
- no test basin in donor pool;
- no spatial neighbour of the test basin in training (buffer).

### 9.3 Level 2 — nested spatial cross-validation

**Outer loop:** leave-one-cluster-out. Clusters are defined from static attributes (e.g., K-means or hierarchical clustering), not from D2F outcomes. Use multiple cluster counts (e.g., 5, 8, 12) and multiple seeds.

**Inner loop:** 5-fold CV within the training clusters for hyperparameter tuning and calibration.

**Buffer:** exclude training basins within a distance threshold of the test basin (e.g., 50, 100, 200 km). Report the distance distribution and the number of basins removed.

**Why:** spatial autocorrelation makes random CV optimistic. Stock (2025) shows block size is the most consequential choice; leaving out whole sub-basins is often best.

**Report:**

- number of outer folds;
- basins per fold;
- cluster composition;
- buffer distance;
- map of folds.

### 9.4 Level 3 — temporal and cross-dataset transfer

- **Temporal holdout:** train 1981–2000, test 2001–2016; reverse.
- **Cross-region:** train western North America, test eastern; or train snow-dominated, test rain-dominated.
- **Cross-dataset:** train HYSETS, test CARAVAN basins (or a matched subset).
- **Extrapolation diagnostics:** area of applicability (Meyer & Pebesma, 2021); flag test basins outside the training attribute space.

A model that only works in interpolation is still useful, but the claim must be limited.

### 9.5 Level 4 — event-level probabilistic validation

The unit of validation is the **drought event at issue time**, not the basin-average.

**Occurrence:**

| Metric | Purpose |
|---|---|
| Brier score | Overall probability accuracy |
| Brier skill score vs climatology | Whether the model beats a naive baseline |
| Log loss | Penalizes confident wrong predictions |
| ROC-AUC | Discrimination |
| Reliability diagram / calibration slope | Calibration |
| Sharpness | Width of predicted probabilities |
| Precision–recall | Rare-event performance |

**Timing:**

| Metric | Purpose |
|---|---|
| CRPS | Proper score for the full predictive distribution |
| Log score | Proper score for the predictive density |
| MAE/RMSE of median duration | Deterministic summary |
| PIT histogram | Calibration of the distribution |
| 50% and 90% interval coverage | Uncertainty coverage |
| Interval width | Sharpness |

**Lead-time probabilities:**

- Brier score and reliability for `P(flood ≤ 7/14/21/90 days)`;
- Brier skill score vs climatology and vs the current HkNN upper bound;
- calibration by lead time and by hydroclimate cluster.

**Aggregation:**

- report basin-level and event-level distributions, not only pooled averages;
- use cluster bootstrap by basin to quantify uncertainty;
- show maps of skill, not only global means.

### 9.6 Baselines and ablations

At minimum:

1. Climatological transition probability.
2. Regional mean `θ`.
3. Robust linear regression.
4. Attribute-only HkNN (no target τ).
5. Predicted-τ HkNN.
6. Current observed-τ HkNN (upper bound, clearly labelled).
7. Direct two-stage model without copula.
8. Model without dynamic drought proxy.
9. Model without static attributes.
10. Occurrence-only model vs occurrence + timing.

The ablation table is where the paper earns credibility. If the leakage-free model loses skill, say so.

### 9.7 Minimum evidence package

| Evidence | Required? | Where |
|---|---|---|
| Stepwise cohort definition, independent of outcome | Yes | Methods + table |
| Event-definition sensitivity | Yes | Results + figure |
| Leakage audit table | Yes | Methods |
| Nested spatial CV with buffers | Yes | Methods + map |
| Temporal holdout | Yes | Results |
| Cross-region or cross-dataset transfer | Strongly recommended | Results |
| Occurrence Brier/log/reliability | Yes | Results |
| Timing CRPS/PIT/coverage | Yes | Results |
| Lead-time probabilities (7/14/21/90 d) | Yes | Results |
| Baselines and ablations | Yes | Results |
| Code/data availability | Yes | Data statement |

---

## 10. Three paper options

### Option A — Diagnostic paper (fast, lower risk)

**Title:** *How much of copula-based D2F regionalization skill is target leakage?*

Use the existing 152 basins. Remove target τ, compare attribute-only and predicted-τ HkNN. Report the inflation. Add event-level validation if possible.

- **Data:** already available.
- **Time:** 3–6 months.
- **Novelty:** moderate; a methodological caution.
- **Risk:** may be seen as a negative result or a correction, not a new framework.
- **Use:** preliminary paper or chapter; useful to establish the leakage result before the main paper.

### Option B — Main paper (recommended)

**Title:** *Leakage-free prediction of drought-to-flood occurrence and timing in pseudo-ungauged catchments*

Use all 1,688 HYSETS basins (or a predictor-defined cohort), HYSETS forcing, 216 attributes, and the two-stage issue-time model. Compare copula and direct paths. Validate with nested spatial CV and event-level scores.

- **Data:** HYSETS forcing download; attributes already present; optional soil moisture.
- **Time:** 9–12 months.
- **Novelty:** strong if the validation is executed.
- **Risk:** moderate; the 2026 literature is moving fast.
- **Use:** the WRR replacement paper.

### Option C — Ambitious paper (highest impact, highest risk)

**Title:** *Operational drought-to-flood early warning in ungauged catchments using satellite soil moisture and catchment attributes*

Add ERA5-Land/GLEAM/SMAP soil moisture, test in an independent region, and demonstrate a real forecast case.

- **Data:** additional satellite/reanalysis data; a true external test region.
- **Time:** 12–18 months.
- **Novelty:** very strong.
- **Risk:** high; data alignment and external validation are hard.
- **Use:** follow-up paper or the main paper if the team can secure the data and case study.

**Recommendation:** Do Option B. Use Option A as a preliminary diagnostic. Keep Option C as the follow-up.

---

## 11. Scoop risk and monitoring

The space is crowded and moving quickly. The following would reduce or eliminate the novelty:

| Risk | Why it matters | Mitigation |
|---|---|---|
| A 2026–2027 paper does ungauged D2F regionalization | Direct scoop | Monitor monthly; publish preprint early |
| A paper predicts D2F occurrence + timing with ML | Narrows the gap | Emphasize leakage audit and event-level validation |
| A paper uses CARAVAN attributes for D2F | Weakens data novelty | Data are not the novelty; validation is |
| A paper critiques target τ leakage | Weakens the diagnostic contribution | Make the leakage quantification a core result, not a side note |
| A paper defines D2F at issue time | Weakens the formulation novelty | Cite it and differentiate on ungauged transfer |

**Monitoring queries** (replay monthly):

- `"drought-to-flood" AND ("ungauged" OR "regionalization")`
- `"drought-flood" AND ("prediction" OR "forecast") AND ("catchment attributes" OR "machine learning")`
- `"drought-to-flood transition" AND ("spatial cross-validation" OR "probabilistic")`
- `"compound drought" AND "flood" AND "prediction"`
- `"drought-flood abrupt alternation" AND ("prediction" OR "forecast")`

---

## 12. Bottom line for the project

1. **The copula is not the paper.** The paper is the validation design and the ungauged, issue-time formulation.
2. **The current 152-basin analysis is an upper bound.** It is outcome-selected and uses target τ. It cannot support an operational ungauged claim.
3. **The data are sufficient for a minimum viable paper.** HYSETS streamflow gives labels; HYSETS attributes and forcing give predictors. Soil moisture is optional.
4. **The main missing ingredient is not data; it is the validation protocol.** Nested spatial CV, leakage audit, event-level scores, and ablations are the contribution.
5. **The closest competitor is Anderson et al. (2026, ERL).** Cite it, differentiate on ungauged transfer and event-level validation, and do not claim transition probability itself as new.
6. **The authors’ own Zenodo record is prior disclosure.** Cite it and make the new paper substantially different.
7. **Do not claim “first” without Scopus/WoS and Chinese-language searches.** The query log is ready; institutional access is the only missing piece.

---

## Appendix A — Curated references

### D2F definition, occurrence, and drivers

| # | Authors | Year | Title | Venue | DOI |
|---:|---|---:|---|---|---|
| 1 | Jonas Götte; Manuela I. Brunner | 2024 | Hydrological Drought‐To‐Flood Transitions Across Different Hydroclimates in the United States | Water Resources Research | [10.1029/2023WR036504](https://doi.org/10.1029/2023WR036504) |
| 2 | Bailey J. Anderson; Eduardo Muñoz-Castro; Lena M. Tallaksen; et al. | 2025 | What is a drought-to-flood transition? Pitfalls and recommendations for defining consecutive hydrological extreme events | Hydrology and Earth System Sciences | [10.5194/hess-29-6069-2025](https://doi.org/10.5194/hess-29-6069-2025) |
| 3 | Bailey J Anderson; Maybritt Schillinger; Eduardo Muñoz-Castro; et al. | 2026 | How extreme are transitions in streamflow? A conditional probability approach | Environmental Research Letters | [10.1088/1748-9326/ae6d19](https://doi.org/10.1088/1748-9326/ae6d19) |
| 4 | Marlies H. Barendrecht; Alessia Matanó; Heidi Mendoza; et al. | 2024 | Exploring drought‐to‐flood interactions and dynamics: A global case review | WIREs Water | [10.1002/wat2.1726](https://doi.org/10.1002/wat2.1726) |
| 5 | Alessia Matanó; Wouter R Berghuijs; Maurizio Mazzoleni; et al. | 2024 | Compound and consecutive drought-flood events at a global scale | Environmental Research Letters | [10.1088/1748-9326/ad4b46](https://doi.org/10.1088/1748-9326/ad4b46) |
| 6 | Muñoz Castro, E.; Anderson, B. J.; Astagneau, P. C.; et al. | 2026 | How well do hydrological models simulate streamflow extremes and drought-to-flood transitions? | Hydrology and Earth System Sciences | [10.5194/hess-30-825-2026](https://doi.org/10.5194/hess-30-825-2026) |
| 7 | Manuela Irene Brunner | 2023 | Floods and droughts: a multivariate perspective | Hydrology and Earth System Sciences | [10.5194/hess-27-2479-2023](https://doi.org/10.5194/hess-27-2479-2023) |
| 8 | Zhiyong Liu; Linyin Cheng; Xiaojun Wang; et al. | 2022 | A probabilistic framework for sequential drought-fluvial identification, probability estimation and prediction | Journal of Hydrology | [10.1016/j.jhydrol.2022.128115](https://doi.org/10.1016/j.jhydrol.2022.128115) |

### D2F / DFAA prediction and projection

| # | Authors | Year | Title | Venue | DOI |
|---:|---|---:|---|---|---|
| 9 | Yifei Wang; Xing Yuan; Shiyu Zhou | 2026 | Subseasonal Ensemble Prediction of the 2024 Abrupt Drought-to-Flood Transition in Henan Province, China | Water | [10.3390/w18050635](https://doi.org/10.3390/w18050635) |
| 10 | Yubing Wang; Si Chen; Kedi Fang; et al. | 2026 | A cascaded deep learning framework for improved forecasting of drought-flood abrupt alternation events in the Hanjiang River Basin | Journal of Hydrology: Regional Studies | [10.1016/j.ejrh.2026.103881](https://doi.org/10.1016/j.ejrh.2026.103881) |
| 11 | Jiaxin Ren; Weiguang Wang; Jia Wei; et al. | 2023 | Evolution and prediction of drought-flood abrupt alternation events in Huang-Huai-Hai River Basin, China | Science of The Total Environment | [10.1016/j.scitotenv.2023.161707](https://doi.org/10.1016/j.scitotenv.2023.161707) |
| 12 | Yiming Tong; Yu Chen; Yanping Qu; et al. | 2025 | Evolution and prediction of drought-flood abrupt alternation in mainland China using an improved index | Climate Dynamics | [10.1007/s00382-025-07885-4](https://doi.org/10.1007/s00382-025-07885-4) |
| 13 | Zeqiang Chen; Xinghao Li; Xiang Zhang; et al. | 2025 | Global drought-flood abrupt alternation: Spatio-temporal patterns, drivers, and projections | The Innovation Geoscience | [10.59717/j.xinn-geo.2024.100113](https://doi.org/10.59717/j.xinn-geo.2024.100113) |
| 14 | Gengxi Zhang; Huimin Wang; Thian Yew Gan; et al. | 2025 | A comprehensive review of recent progress on the drought-flood abrupt alternation | Journal of Hydrology | [10.1016/j.jhydrol.2025.133806](https://doi.org/10.1016/j.jhydrol.2025.133806) |
| 15 | Xiaoyan Bai; Chengxin Zhao; Yihan Tang; et al. | 2023 | Identification, physical mechanisms and impacts of drought–flood abrupt alternation: a review | Frontiers in Earth Science | [10.3389/feart.2023.1203603](https://doi.org/10.3389/feart.2023.1203603) |

### Copula dependence and regionalization

| # | Authors | Year | Title | Venue | DOI |
|---:|---|---:|---|---|---|
| 16 | Luis Samaniego; András Bárdossy; Rohini Kumar | 2010 | Streamflow prediction in ungauged catchments using copula‐based dissimilarity measures | Water Resources Research | [10.1029/2008WR007695](https://doi.org/10.1029/2008WR007695) |
| 17 | Martin Durocher; Fateh Chebana; Taha B.M.J. Ouarda | 2016 | On the prediction of extreme flood quantiles at ungauged locations with spatial copula | Journal of Hydrology | [10.1016/j.jhydrol.2015.12.029](https://doi.org/10.1016/j.jhydrol.2015.12.029) |
| 18 | Martin Durocher; Donald H. Burn; Shabnam Mostofi Zadeh | 2018 | A nationwide regional flood frequency analysis at ungauged sites using ROI/GLS with copulas and super regions | Journal of Hydrology | [10.1016/j.jhydrol.2018.10.011](https://doi.org/10.1016/j.jhydrol.2018.10.011) |
| 19 | Tian Lan; Jiajia Zhang; Huanhuan Li; et al. | 2025 | Flow duration curve prediction: A framework integrating regionalization and copula model | Journal of Hydrology | [10.1016/j.jhydrol.2024.132364](https://doi.org/10.1016/j.jhydrol.2024.132364) |
| 20 | Duy Anh Alexandre; Chiranjib Chaudhuri; Jasmin Gill-Fortin | 2024 | Novel extensions to the Fisher copula to model  flood spatial dependence over North America | Hydrology and Earth System Sciences | [10.5194/hess-28-5069-2024](https://doi.org/10.5194/hess-28-5069-2024) |
| 21 | Haijiang Wu; Xiaoling Su; Vijay P. Singh; et al. | 2021 | Agricultural Drought Prediction Based on Conditional Distributions of Vine Copulas | Water Resources Research | [10.1029/2021WR029562](https://doi.org/10.1029/2021WR029562) |

### PUB, similarity, and machine learning

| # | Authors | Year | Title | Venue | DOI |
|---:|---|---:|---|---|---|
| 22 | Frederik Kratzert; Daniel Klotz; Mathew Herrnegger; et al. | 2019 | Toward Improved Predictions in Ungauged Basins: Exploiting the Power of Machine Learning | Water Resources Research | [10.1029/2019WR026065](https://doi.org/10.1029/2019WR026065) |
| 23 | Richard Arsenault; Jean-Luc Martel; Frédéric Brunet; et al. | 2023 | Continuous streamflow prediction in ungauged  basins: long short-term memory neural networks  clearly outperform traditional hydrological models | Hydrology and Earth System Sciences | [10.5194/hess-27-139-2023](https://doi.org/10.5194/hess-27-139-2023) |
| 24 | Sandra Pool; Marc Vis; Jan Seibert | 2021 | Regionalization for Ungauged Catchments — Lessons Learned From a Comparative Large‐Sample Study | Water Resources Research | [10.1029/2021WR030437](https://doi.org/10.1029/2021WR030437) |
| 25 | Thorsten Wagener; Murugesu Sivapalan; Peter Troch; et al. | 2007 | Catchment Classification and Hydrologic Similarity | Geography Compass | [10.1111/j.1749-8198.2007.00039.x](https://doi.org/10.1111/j.1749-8198.2007.00039.x) |
| 26 | J. Parajka; A. Viglione; M. Rogger; et al. | 2013 | Comparative assessment of predictions in ungauged basins – Part 1: Runoff-hydrograph studies | Hydrology and Earth System Sciences | [10.5194/hess-17-1783-2013](https://doi.org/10.5194/hess-17-1783-2013) |
| 27 | J. L. Salinas; G. Laaha; M. Rogger; et al. | 2013 | Comparative assessment of predictions in ungauged basins – Part 2: Flood and low flow studies | Hydrology and Earth System Sciences | [10.5194/hess-17-2637-2013](https://doi.org/10.5194/hess-17-2637-2013) |
| 28 | Grey Nearing; Deborah Cohen; Vusumuzi Dube; et al. | 2024 | Global prediction of extreme floods in ungauged watersheds | Nature | [10.1038/s41586-024-07145-1](https://doi.org/10.1038/s41586-024-07145-1) |
| 29 | M. Hrachowitz; H.H.G. Savenije; G. Blöschl; et al. | 2013 | A decade of Predictions in Ungauged Basins (PUB)—a review | Hydrological Sciences Journal | [10.1080/02626667.2013.803183](https://doi.org/10.1080/02626667.2013.803183) |

### Validation, leakage, and probabilistic scores

| # | Authors | Year | Title | Venue | DOI |
|---:|---|---:|---|---|---|
| 30 | David R. Roberts; Volker Bahn; Simone Ciuti; et al. | 2017 | Cross‐validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure | Ecography | [10.1111/ecog.02881](https://doi.org/10.1111/ecog.02881) |
| 31 | Hanna Meyer; Edzer Pebesma | 2021 | Predicting into unknown space? Estimating the area of applicability of spatial prediction models | Methods in Ecology and Evolution | [10.1111/2041-210X.13650](https://doi.org/10.1111/2041-210X.13650) |
| 32 | Andy Stock | 2025 | Choosing blocks for spatial cross-validation: lessons from a marine remote sensing case study | Frontiers in Remote Sensing | [10.3389/frsen.2025.1531097](https://doi.org/10.3389/frsen.2025.1531097) |
| 33 | Stock, A.; Gregr, E. J.; Chan, K. M. A. | 2023 | Data leakage jeopardizes ecological applications of machine learning | Nature Ecology & Evolution | [10.1038/s41559-023-02162-1](https://doi.org/10.1038/s41559-023-02162-1) |
| 34 | Tilmann Gneiting; Adrian E Raftery | 2007 | Strictly Proper Scoring Rules, Prediction, and Estimation | Journal of the American Statistical Association | [10.1198/016214506000001437](https://doi.org/10.1198/016214506000001437) |
| 35 | F. Laio; S. Tamea | 2007 | Verification tools for probabilistic forecasts of continuous hydrological variables | Hydrology and Earth System Sciences | [10.5194/hess-11-1267-2007](https://doi.org/10.5194/hess-11-1267-2007) |
| 36 | Pierre Ploton; Frédéric Mortier; Maxime Réjou-Méchain; et al. | 2020 | Spatial validation reveals poor predictive performance of large-scale ecological mapping models | Nature Communications | [10.1038/s41467-020-18321-y](https://doi.org/10.1038/s41467-020-18321-y) |
| 37 | Bettina Schaefli; Hoshin V. Gupta | 2007 | Do Nash values have value? | Hydrological Processes | [10.1002/hyp.6825](https://doi.org/10.1002/hyp.6825) |
| 38 | Hoshin V. Gupta; Harald Kling; Koray K. Yilmaz; et al. | 2009 | Decomposition of the mean squared error and NSE performance criteria: Implications for improving hydrological modelling | Journal of Hydrology | [10.1016/j.jhydrol.2009.08.003](https://doi.org/10.1016/j.jhydrol.2009.08.003) |
| 39 | Manuela I. Brunner; Louise Slater; Lena M. Tallaksen; et al. | 2021 | Challenges in modeling and predicting floods and droughts: A review | WIREs Water | [10.1002/wat2.1520](https://doi.org/10.1002/wat2.1520) |

### Data

| # | Authors | Year | Title | Venue | DOI |
|---:|---|---:|---|---|---|
| 40 | Arsenault, R.; Brissette, F.; Martel, J.-L.; et al. | 2020 | A comprehensive, multisource database for hydrometeorological modeling of 14,425 North American watersheds | Scientific Data | [10.1038/s41597-020-00583-2](https://doi.org/10.1038/s41597-020-00583-2) |
| 41 | Frederik Kratzert; Grey Nearing; Nans Addor; et al. | 2023 | Caravan - A global community dataset for large-sample hydrology | Scientific Data | [10.1038/s41597-023-01975-w](https://doi.org/10.1038/s41597-023-01975-w) |
| 42 | Nans Addor; Andrew J. Newman; Naoki Mizukami; et al. | 2017 | The CAMELS data set: catchment attributes and meteorology for large-sample studies | Hydrology and Earth System Sciences | [10.5194/hess-21-5293-2017](https://doi.org/10.5194/hess-21-5293-2017) |

---

## Appendix B — Search log

The full query log is in `03_results/prior-art/search_log.csv`. It contains, for every query:

- database;
- category;
- exact query string;
- ranking (relevance or citations);
- total hits reported by OpenAlex;
- number retrieved;
- status.

The de-duplicated record set is in `03_results/prior-art/prior_art_records.csv`; the title/abstract core set is in `03_results/prior-art/prior_art_core.csv`.

### Query strings

| Category | Query |
|---|---|
| D2F | `"drought to flood"` |
| D2F | `"drought-to-flood"` |
| D2F | `"drought flood transition"` |
| D2F | `"drought-flood transition"` |
| D2F | `"drought-flood abrupt alternation"` |
| D2F | `"drought flood abrupt alternation"` |
| D2F | `"dry-wet transition"` |
| D2F | `"dry-wet abrupt alternation"` |
| D2F | `"flood after drought"` |
| D2F | `"drought to flood transition"` |
| D2F | `"successive drought" AND "flood"` |
| D2F | `"consecutive drought" AND "flood"` |
| D2F | `"compound drought" AND "flood"` |
| D2F | `"drought" AND "flood" AND "transition probability"` |
| COPULA | `"copula" AND "drought" AND "flood"` |
| COPULA | `"copula" AND "streamflow" AND "drought"` |
| COPULA | `"copula" AND "ungauged"` |
| COPULA | `"copula" AND "regionalization"` |
| COPULA | `"copula-based" AND "regionalization"` |
| COPULA | `"copula" AND "parameter regionalization"` |
| COPULA | `"copula" AND "joint probability" AND "drought"` |
| COPULA | `"copula" AND "bivariate" AND "flood"` |
| PUB | `"prediction in ungauged basins"` |
| PUB | `"ungauged" AND "machine learning" AND "streamflow"` |
| PUB | `"ungauged" AND "probabilistic" AND "flood"` |
| PUB | `"regionalization" AND "catchment attributes"` |
| PUB | `"hydrological similarity" AND "ungauged"` |
| PUB | `"donor basin" AND "ungauged"` |
| EWS | `"drought early warning"` |
| EWS | `"drought forecasting" AND "machine learning"` |
| EWS | `"drought indicator" AND "streamflow"` |
| EWS | `"SPI" AND "SPEI" AND "streamflow drought"` |
| EWS | `"soil moisture" AND "drought" AND "early warning"` |
| VALID | `"spatial cross-validation" AND "hydrology"` |
| VALID | `"leave-one-out" AND "ungauged" AND "catchment"` |
| VALID | `"model transferability" AND "catchment"` |
| VALID | `"data leakage" AND "hydrology"` |
| VALID | `"proper scoring rule" AND "hydrology"` |
| VALID | `"CRPS" AND "hydrological ensemble"` |
| DATA | `"Caravan" AND "catchment" AND "streamflow"` |
| DATA | `"HYSETS"` |
| DATA | `"CAMELS" AND "catchment attributes"` |

### Scopus / Web of Science replay

The ready-to-paste strings are in `05_documents/scopus_wos_query_playbook.md`, with the same 42 queries in `03_results/prior-art/scopus_wos_queries.csv`.

Use the same strings with:

- **Scopus:** `TITLE-ABS-KEY(<query>)`, document type `ar` OR `re`, language `English`, date `2000-2026`.
- **Web of Science:** `TS=(<query>)`, document type `Article` OR `Review`, language `English`, date `2000-2026`.

Drop exports into `03_results/prior-art/scopus/` and `03_results/prior-art/wos/`, then run `python 02_scripts/19_merge_scopus_wos.py` to report overlap with the OpenAlex set and any records that are new. Record the exact date, result count, and export format. Add the counts to the paper's search table if a “first” claim is made.

---

## Appendix C — Reproducibility

| File | Purpose |
|---|---|
| `02_scripts/14_prior_art_search.py` | Runs the OpenAlex queries and writes the search log and record tables |
| `02_scripts/15_build_reference_shortlist.py` | Verifies curated DOIs with Crossref (caches resolved rows) |
| `02_scripts/16_render_reference_table.py` | Renders Appendix A from the verified CSV |
| `02_scripts/17_finalize_prior_art_docx.py` | Landscape layout, table styling, TOC refresh |
| `02_scripts/18_build_scopus_wos_playbook.py` | Builds the Scopus/WoS replay playbook from the query log |
| `02_scripts/19_merge_scopus_wos.py` | Reconciles subscription-database exports with the OpenAlex set |
| `03_results/prior-art/search_log.csv` | Full query log |
| `03_results/prior-art/prior_art_records.csv` | 3,581 de-duplicated records |
| `03_results/prior-art/prior_art_core.csv` | 1,850 title/abstract-screened records |
| `03_results/prior-art/key_references.csv` | Curated DOI-verified reference set (42/42 resolved) |
| `03_results/prior-art/reference_table.md` | Rendered Appendix A |

**Reproduce:**

```bash
python 02_scripts/14_prior_art_search.py
python 02_scripts/15_build_reference_shortlist.py
python 02_scripts/16_render_reference_table.py
pandoc 05_documents/prior_art_search.md -o 05_documents/prior_art_search.docx --toc --toc-depth=2
python 02_scripts/17_finalize_prior_art_docx.py
```

The scripts require `pandas` and `requests`. OpenAlex and Crossref are queried with a polite `mailto` parameter. Re-running after a rate-limit failure is safe: cached raw responses are reused.

---

## Appendix D — Condensed prior-art section for the manuscript

This version is written to be pasted into the Introduction. It is deliberately short and avoids “first” claims.

### D.1 What is already known

Drought-to-flood (D2F) transitions are now recognized as a distinct compound hazard rather than a coincidence of independent extremes. Götte and Brunner (2024) showed that transition lengths across the contiguous United States vary strongly in space, with snowmelt as the dominant driver in high-elevation catchments and reservoir management reducing short transitions in snow-dominated basins. Matanó et al. (2024) found that roughly one quarter of floods globally are preceded by or occur during drought, and that a substantial minority of D2F events have flood timing shifted by two to three months. Barendrecht et al. (2024) synthesized the global case evidence on D2F interactions and impacts. These studies establish that D2F events are real, spatially coherent, and hydrologically mediated; they do not provide a predictive framework for ungauged catchments.

The definition of a D2F event is itself consequential. Anderson et al. (2025) demonstrated that threshold-level methods change the number and timing of detected transitions, that the maximum drought-to-flood interval strongly affects detection, and that commonly applied methods may fail to detect events with documented impacts. Anderson et al. (2026) extended this critique by estimating conditional probabilities of large streamflow swings across severity levels and timescales in 4,299 European catchments, showing spatially coherent transition likelihoods and the importance of low-flow duration and season. Their analysis is the closest conceptual precursor to a transition-probability framework, but it is not an ungauged regionalization and does not produce lead-time-specific operational forecasts.

Parallel work has examined whether hydrological models reproduce D2F transitions. Muñoz-Castro et al. (2026) calibrated four conceptual models in 63 catchments and found that KGE performance does not guarantee good detection of extremes or transitions; timing skill is decisive, and D2F representation is generally poor in semi-arid and high-mountain catchments. This reinforces the need for D2F-specific validation rather than inference from streamflow-model skill.

A large literature frames rapid dry–wet shifts as drought–flood abrupt alternation (DFAA), predominantly in China. It includes daily indices (e.g., SWAP, SDWAI, DFAI, LDFAI), national and basin-scale characterization, CMIP6 projections, and a growing prediction literature using CNN-LSTM, SARIMA, and ensemble machine learning (Ren et al., 2023; Tong et al., 2025; Chen et al., 2025; Wang et al., 2026). These studies demonstrate predictability of DFAA indices in specific regions, but they do not address catchment-level transfer to ungauged basins, and they generally validate index reproduction rather than event-level flood occurrence and timing.

Copula methods are equally mature. Copulas have been used for drought severity–duration–frequency analysis, joint drought and flood risk, flood frequency at ungauged sites, spatial flood dependence, flow-duration-curve regionalization, and copula-based dissimilarity for streamflow prediction in ungauged catchments (Samaniego et al., 2010; spatial copula, 2016; Fisher copula, 2024; flow-duration-curve regionalization, 2025). The broader prediction-in-ungauged-basins literature has moved from regression and similarity toward deep learning, with large-sample evidence that LSTMs outperform traditional models for continuous streamflow (Kratzert et al., 2019; Klotz et al., 2023; Pool et al., 2021) and global demonstrations of extreme-flood prediction in ungauged watersheds (Nearing et al., 2024). These advances set a high baseline for any ungauged claim, but they target streamflow or flood magnitude, not D2F occurrence and timing.

### D.2 What is not yet known

No study identified here jointly addresses four requirements:

1. prediction at a **forecast issue time**, using only information available at that time;
2. restriction to **target-available predictors**, with streamflow-derived quantities confined to label generation;
3. **pseudo-ungauged spatial transfer**, with no target τ, target event pairs, target copula family, target θ, or target marginals;
4. **event-level probabilistic validation** of both occurrence and timing under nested spatial cross-validation, including an explicit audit of target leakage.

The closest studies each address a subset. Anderson et al. (2026) estimate transition probability but do not regionalize to ungauged basins. Liu et al. (2022) propose a probabilistic framework for sequential drought–fluvial events; the indexed record does not indicate a large-sample ungauged regionalization with event-level spatial validation. Samaniego et al. (2010) combine copulas with ungauged prediction, but the target is streamflow rather than D2F. Nearing et al. (2024) predict extreme floods in ungauged watersheds, but not D2F occurrence or transition timing.

### D.3 This study

We reformulate D2F prediction at the forecast issue time and separate label generation from prediction. Streamflow is used only to construct drought, flood, and transition labels. Predictors are restricted to static catchment attributes and target-available hydroclimatic proxies (precipitation, temperature, PET, snow, and optional soil moisture). We decompose the predictive problem into occurrence and timing:

```text
P(flood by t0 + h) = P(flood occurs within H) × P(D ≤ h | flood occurs)
```

and compare a regionalized-copula path with a direct distributional path. We evaluate both under nested spatial cross-validation with distance buffers, temporal holdout, and cross-region transfer, using proper scoring rules (Brier, log score, CRPS), reliability, sharpness, and PIT calibration at the event level. We also quantify how much apparent regionalization skill is attributable to target leakage by comparing observed-τ, predicted-τ, and attribute-only similarity models.

### D.4 Novelty statement

> To our knowledge, no study has jointly predicted D2F occurrence and transition timing at a forecast issue time in pseudo-ungauged catchments using only target-available predictors, with streamflow confined to label generation and with event-level probabilistic validation under nested spatial cross-validation. We further isolate the inflation in regionalization skill caused by target-derived information.

Avoid “first” in the abstract until the Scopus/WoS and Chinese-language searches are complete. “No study identified here” is accurate given the search documented in this brief.
