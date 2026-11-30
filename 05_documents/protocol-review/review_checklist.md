# Review Checklist

**Purpose:** Freeze the protocol before implementation. Tick each item or write a change.

**How to use:** For each decision, keep the recommended default or write your alternative. A protocol cannot be frozen with an open item.

---

## A. Scientific claim

- [ ] **A1.** I accept that the copula is not the novelty.
- [ ] **A2.** I accept that the paper may report a negative result.
- [ ] **A3.** I accept the three objectives in `wrr_study_protocol_v1.md` §3 without adding a fourth.
- [ ] **A4.** I accept the claim boundaries in §2.4: no “first,” no “operational system,” no real-time forecast claim.

**Comments:**

---

## B. Prediction problem

| ID | Decision | Recommended default | Your choice |
|---|---|---|---|
| P1 | Main drought trigger | 90-day rain-minus-evaporation index ≤ −1 for 14 days | |
| P2 | Severity window | Trailing 30 days | |
| P3 | Main flood threshold | 90th percentile of annual maxima, estimated on development data | |
| P4 | Ungauged threshold handling | Regionalize the threshold from donors and score threshold prediction separately | |
| P5 | Main forecast horizon | 30 days for occurrence; 90 days for the full path | |
| P6 | Issue schedule | One index issue per drought episode; weekly updates only as sensitivity | |

- [ ] **B1.** I approve P1–P6 as selected above.
- [ ] **B2.** I understand the endpoint is “flood onset during or after a drought,” not a literal drought-end-to-flood transition.

**Comments:**

---

## C. Cohort and data

| ID | Decision | Recommended default | Your choice |
|---|---|---|---|
| P12 | Regulation handling | Acquire metadata; otherwise restrict to documented natural basins and state the limitation | |
| P15 | Missing map projection | Resolve before any distance, buffer, or block calculation; do not guess | |
| P16 | Streamflow-derived attributes | Exclude `run_mm_syr` and any other flow-derived attribute from operational predictors | |
| P17 | External groups | Use all six groups only after boundary/signature de-duplication; do not call CAMELS a clean external set | |

- [ ] **C1.** I approve the cohort rules in §7.1, including zero-flood episodes.
- [ ] **C2.** I approve the data readiness gates D1–D10 in §6.5.
- [ ] **C3.** I accept that implementation waits until the open data gates are closed or formally waived.

**Comments:**

---

## D. Models

- [ ] **D1.** I approve the M0–M8 ladder in §8.1.
- [ ] **D2.** I approve M3 as the main baseline and M6 as the main test.
- [ ] **D3.** I approve the same learner family, cases, tuning budget, and calibration for M3 and M6.
- [ ] **D4.** I accept that M7 and M8 are diagnostics only and cannot support operational claims.

**Comments:**

---

## E. Validation

| ID | Decision | Recommended default | Your choice |
|---|---|---|---|
| P7 | Spatial blocks | Predeclared hydrologic/geographic regions | |
| P8 | Buffer rule | Connectivity/correlation based, with one alternative | |
| P9 | Rolling origins | Predeclared origins across the analysis period | |
| P10 | External target | Non-overlapping CAMELS-AUS/BR/CL/GB/LAMAH after screening | |
| P11 | External degradation allowance | To be fixed now: ____ Brier / ____ % relative | |

- [ ] **E1.** I approve nested spatial-block rolling-origin validation as the primary design.
- [ ] **E2.** I approve 90-day purging and episode embargo.
- [ ] **E3.** I accept that random cross-validation is a diagnostic only.

**Comments:**

---

## F. Scoring and gates

| ID | Decision | Recommended default | Your choice |
|---|---|---|---|
| P13 | Calibration margins | Calibration intercept tolerance: ±____; slope tolerance: ±____ | |
| P14 | Minimum subgroup size | At least ____ effective episodes and ____ catchments | |

- [ ] **F1.** I approve 30-day Brier and 90-day integrated Brier as co-primary.
- [ ] **F2.** I accept CRPS as related secondary evidence, not independent confirmation.
- [ ] **F3.** I approve gates G1–G9 in §12.
- [ ] **F4.** I approve the four-part optimism attribution in §11.

**Comments:**

---

## G. Scope and schedule

- [ ] **G1.** I approve the phased work plan in §16.
- [ ] **G2.** I approve the deliverables list in §15.
- [ ] **G3.** I agree that no model is fitted until this checklist is complete.

**Comments:**

---

## H. Sign-off

| Field | Value |
|---|---|
| Reviewer | |
| Date | |
| Protocol version approved | `v1.0-approved` / changes required |
| Conditions or changes | |
| Authorised to begin Phase 1 | Yes / No |

---

## I. Change log after approval

| Date | Change | Reason | Impact | Rerun needed |
|---|---|---|---|---|
| | | | | |
