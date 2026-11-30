# Protocol Review Package

**Purpose:** A self-contained package to review and approve the revised WRR study design before any data preparation, model fitting, or manuscript rewriting begins.

**Status:** `DRAFT FOR REVIEW` — nothing in this folder is an executed result.

## Start here

| Order | File | What it gives you |
|---:|---|---|
| 1 | `00_plain_language_summary.md` | The whole study in simple words |
| 2 | `flowcharts/07_one_page_summary.md` | The simplest diagram |
| 3 | `wrr_study_protocol_v1.md` | Full protocol: novelty, objectives, method, data, validation, metrics, gates, outcomes, risks, plan |
| 4 | `review_checklist.md` | Decisions to approve or change |
| 5 | `flowcharts/` | Seven Pele flowcharts with playground links |

## Flowcharts

All charts are written in Pele syntax and include a direct playground link.

| Chart | File |
|---|---|
| The whole study in one picture | `flowcharts/01_big_picture.md` |
| Three objectives | `flowcharts/02_three_objectives.md` |
| Data funnel | `flowcharts/03_data_funnel.md` |
| Model comparison | `flowcharts/04_model_ladder.md` |
| Validation | `flowcharts/05_validation.md` |
| Possible outcomes | `flowcharts/06_what_could_happen.md` |
| One-page explanation | `flowcharts/07_one_page_summary.md` |
| Combined document | `flowcharts/all_flowcharts.md` |

Regenerate with:

```powershell
python 02_scripts/23_build_pele_flowcharts.py
```

## What is already fixed by evidence

- Copula regionalization, D2F characterization, conditional transition probability, and ML-based D2F prediction are published. They cannot be the novelty.
- The legacy 152-catchment set is response-selected and uses target Kendall's tau. It is a diagnostic, not an ungauged result.
- The local Caravan tree contains 12,162 HYSETS files with streamflow and forcing, 216 attributes, and 12,162 boundary polygons.
- The boundary shapefile has no `.prj`, so the CRS is unresolved.
- No explicit regulation field exists in the HYSETS attribute tables.
- 642 HYSETS catchments overlap CAMELS; only 30 CAMELS catchments remain after exact screening.

## What needs your decision

1. Drought trigger and severity window.
2. Flood threshold and how it is handled in a truly ungauged basin.
3. Primary horizon and co-primary scores.
4. Spatial blocks, buffer, and rolling origins.
5. External validation target and allowed degradation.
6. Calibration margins and subgroup size.
7. Regulation handling if metadata cannot be found.

These are listed with recommended defaults in `review_checklist.md`.

## Review outcome

When the checklist is complete, the protocol can be frozen as `v1.0-approved`. Only then should implementation begin. The first implementation task will be to encode the approved values in configuration, not to fit a model.

## Related project records

- `05_documents/wrr_revision_design.md` — earlier consolidated design.
- `05_documents/prior_art_scopus_wos_validation.md` — subscription-verified prior art.
- `05_documents/local_data_assessment.md` — measured local data findings.
- `03_results/data-audit/` — machine-readable audit outputs.
- `PROJECT_STATUS.md` — current state and blockers.
