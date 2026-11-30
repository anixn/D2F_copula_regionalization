# Local Caravan/HYSETS Data Assessment for the WRR Revision

**Assessed:** 2026-11-30  
**Source root:** `D:/Datasets/Caravan_2025/`  
**Audit outputs:** `03_results/data-audit/`  
**Status:** Source inventory and variable QC; not a response-independent modeling cohort or scientific validation.

## 1. What is available locally

The source tree contains the data needed to move beyond the legacy streamflow-only preparation:

- **12,162 HYSETS daily CSV files** under `timeseries/hysets/`.
- **42 columns and 26,662 daily rows per HYSETS file**, spanning 1951-01-01 to 2023-12-30.
- **Three HYSETS attribute tables:** Caravan climate summaries, HydroATLAS physiographic/climate attributes, and gauge metadata.
- **HYSETS basin boundaries** under `shapefiles/hysets/`.
- **Six non-HYSETS source groups:** CAMELS, CAMELS-AUS, CAMELS-BR, CAMELS-CL, CAMELS-GB, and LAMAH.
- **Caravan processing code and unit metadata** under `code/`.

This removes the need to search for separate HYSETS forcing files for the minimum revised design. Precipitation, temperature, PET, SWE, radiation, pressure, wind, dewpoint, and ERA5-Land soil moisture are already merged with each gauge record.

## 2. Variable contract confirmed from the local processing code

Source: `code/code/caravan_utils.py` and `code/code/Caravan_part2_local_postprocessing.ipynb`.

| Variable group | Available columns | Unit / interpretation |
|---|---|---|
| Observed streamflow | `streamflow` | Area-normalized daily discharge, mm/d |
| Precipitation | `total_precipitation_sum` | mm/d |
| Temperature | `temperature_2m_min`, `_mean`, `_max` | degrees Celsius |
| Dewpoint | `dewpoint_temperature_2m_min`, `_mean`, `_max` | degrees Celsius |
| PET | `potential_evaporation_sum_ERA5_LAND`; `potential_evaporation_sum_FAO_PENMAN_MONTEITH` | mm/d |
| Snow water equivalent | `snow_depth_water_equivalent_min`, `_mean`, `_max` | mm |
| Solar radiation | `surface_net_solar_radiation_min`, `_mean`, `_max` | W/m2 |
| Thermal radiation | `surface_net_thermal_radiation_min`, `_mean`, `_max` | W/m2 |
| Pressure | `surface_pressure_min`, `_mean`, `_max` | kPa |
| Wind | `u_component_of_wind_10m_min`, `_mean`, `_max`; `v_component_of_wind_10m_min`, `_mean`, `_max` | m/s |
| Soil moisture | `volumetric_soil_water_layer_1_*` | m3/m3, 0–7 cm |
| Soil moisture | `volumetric_soil_water_layer_2_*` | m3/m3, 7–28 cm |
| Soil moisture | `volumetric_soil_water_layer_3_*` | m3/m3, 28–100 cm |
| Soil moisture | `volumetric_soil_water_layer_4_*` | m3/m3, 100–289 cm |

Caravan aggregates ERA5-Land to local gauge time before daily processing. This supports daily hindcast features, but the revised analysis must still document the reanalysis publication latency and must not describe reanalysis as a real-time forecast.

## 3. Coverage findings from the full file scan

The completed per-file coverage checkpoint contains 12,162 records and one common 42-column schema.

| Coverage measure | Catchments |
|---|---:|
| Complete streamflow in 1981–2016 | 1,757 |
| At least 90% streamflow completeness in 1981–2016 | 2,430 |
| No streamflow in 1981–2016 | 3,188 |
| Complete streamflow and core forcing in 1981–2016 | 1,757 |
| Complete 1981–2016 but maximum streamflow gap >30 days elsewhere in the record | 97 |

The median streamflow record contains about 15.1 years of observed daily values. Forcing calendars are complete and identical across all 12,162 files, but observed streamflow availability is highly uneven. Therefore:

- 1981–2016 completeness must be evaluated per catchment rather than assumed from the forcing calendar;
- a common-period cohort should be defined from coverage and response-independent criteria, not from D2F outcomes;
- complete 90-day follow-up windows can be used even when the full 1981–2016 record is incomplete, subject to the final cohort rule;
- the revised analysis may use post-2016 forcing for sensitivity/extension, but streamflow labels end earlier for many catchments;
- the full audit counts do not yet incorporate attribute provenance, regulation, CRS, or external-overlap eligibility.

## 4. Implications for the three objectives

### Objective 1 — Leakage-free prediction problem

The required forcing is present locally. The revised preparation can compute the proposed `P - PET` drought trigger, antecedent precipitation/temperature/snow/wetness features, and issue-time tables without downloading another forcing product.

The main remaining work is:

- verify record and forcing completeness per catchment;
- decide the common analysis period and rolling origins;
- construct one index issue per forcing-defined drought episode;
- retain episodes with no subsequent flood;
- enforce complete 90-day outcome follow-up;
- keep target streamflow out of the pseudo-ungauged feature matrix;
- audit streamflow-derived static attributes before using them.

### Objective 2 — Incremental dependence value

The local files support matched direct and dependence-augmented models because both can use the same antecedent forcing and static attributes. Streamflow remains available for labels and for training donor dependence relationships, but not as a target predictor.

The current data do not remove the need for causal donor timing. A donor issue window must satisfy `s + 90 <= t0`; holding out a catchment spatially while using its future labels is not valid.

### Objective 3 — Domain of transfer

The non-HYSETS groups provide candidate external catchments, but they are not an external test set yet. CARAVAN contains HYSETS and CAMELS, so exact and near-overlap must be removed. External validation also requires harmonized event definitions, attributes, forcing, and forecast origins.

## 5. Data gaps and risks

| Issue | Current finding | Required action |
|---|---|---|
| Boundary CRS | The HYSETS shapefile has `.shp`, `.shx`, `.dbf`, and `.cpg` but no `.prj` | Resolve and document CRS before metric buffers, block construction, or overlap distances |
| Regulation | No explicit dam/reservoir/regulation column was found in the three HYSETS attribute tables | Acquire an external regulation layer or restrict/stratify claims using a documented proxy; do not infer regulation from gauge names alone |
| Static-attribute leakage | HydroATLAS includes runoff-related candidates such as `run_mm_syr` | Review provenance; exclude or regionalize streamflow-derived signatures before pseudo-ungauged use |
| External overlap | 641 CAMELS station numbers overlap HYSETS; one exact coordinate match identifies the same catchment, giving a 642-catchment minimum HYSETS union and leaving 30 CAMELS catchments after exact screening | Remove overlap by ID, coordinates, boundaries, and streamflow signatures; freeze the external cohort before scoring |
| Licences | The local BSD-3-Clause licence is for code; dataset-specific licence/info files were not found | Obtain Caravan/HYSETS/CAMELS source licences and redistribution terms before publication or sharing derived data |
| Availability latency | ERA5-Land is reanalysis, not a forecast product | Document release latency and use issue-time-causal hindcast terminology |
| Legacy matrix | The historical 1,688-catchment processed matrix is absent from the project tree | Use the local per-gauge source files for revised preparation; retain legacy results only as diagnostics |
| Threshold transfer | Observed target annual-maxima thresholds are unavailable in a truly ungauged basin | Regionalize flood thresholds from donors and evaluate threshold prediction separately |

## 6. Recommended data workflow

1. Run the read-only inventory and variable QC scripts.
2. Resolve CRS, licences, and regulation metadata.
3. Build a stable `gauge_id` crosswalk across time series, attributes, boundaries, and external groups.
4. Define the common analysis period and rolling origins from verified coverage, not from D2F outcomes.
5. Apply response-independent catchment criteria and retain zero-flood catchments.
6. Construct forcing-only drought triggers and issue-time features.
7. Construct streamflow labels, complete-window rules, and censoring.
8. Remove target streamflow/streamflow-derived attributes from operational predictors.
9. Freeze nested spatial-block rolling-origin folds and causal donor pools.
10. Lock a de-duplicated external cohort before external model evaluation.

## 7. What not to do

- Do not rerun the legacy 1,688/152-catchment selection as the revised cohort.
- Do not use target Kendall's tau, copula parameters, or target flow-derived attributes as pseudo-ungauged predictors.
- Do not treat missing streamflow as no flood.
- Do not use completed drought severity or future drought end at issue time.
- Do not use future donor outcomes merely because the target catchment is spatially held out.
- Do not call CARAVAN an external dataset without removing HYSETS/CAMELS overlap.
- Do not calculate distance buffers until the HYSETS CRS is resolved.
- Do not redistribute source or derived data until dataset-specific licences are verified.

## 8. Attribute, boundary, and external-source findings

- The three HYSETS attribute tables each contain 12,162 rows and match all time-series IDs.
- Caravan attributes have 15 columns, HydroATLAS attributes have 197, and gauge metadata has 6. The combined unique attribute count is 216, including one shared `gauge_id` column.
- The HYSETS shapefile contains 12,162 valid, non-empty polygons with unique IDs matching all time-series files. It has no `.prj`, so its CRS remains unknown.
- One HydroATLAS runoff-related candidate, `run_mm_syr`, requires provenance review before pseudo-ungauged use.
- The six external groups contain 3,797 time-series files: CAMELS 671, CAMELS-AUS 221, CAMELS-BR 870, CAMELS-CL 505, CAMELS-GB 671, and LAMAH 859.
- CAMELS has 641 exact station-number overlaps with HYSETS. The one exact coordinate match is the same catchment (`02430615`), so the minimum HYSETS union overlap is 642 and 30 CAMELS catchments remain after exact ID/coordinate screening.
- Exact numeric-ID overlaps with HYSETS are 3 for CAMELS-BR, 1 for CAMELS-CL, 4 for CAMELS-GB, and 1 for LAMAH; CAMELS-AUS has none. These are minimum overlap counts, not proof of independence.

## 9. Current conclusion

The local Caravan_2025 tree is sufficient for the **minimum revised HYSETS hindcast study** from a variable-availability perspective. It contains the required forcing and candidate external catchments. The remaining blockers are methodological and provenance-related—CRS, regulation metadata, attribute leakage, temporal availability, overlap removal, and licences—not a lack of streamflow or meteorological data.
