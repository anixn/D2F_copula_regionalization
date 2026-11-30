# Local Caravan/HYSETS Source Audit

**Audit script:** `02_scripts/21_audit_caravan_sources.R`  
**Default source root:** `D:/Datasets/Caravan_2025`  
**Audit date:** 2026-11-30  
**Status:** Full source inventory and focused variable QC completed. The audit is read-only and does not construct the revised modeling cohort.

## Confirmed source-tree contents

- `timeseries/hysets/`: 12,162 daily CSV files.
- Each HYSETS CSV: 42 columns combining observed area-normalized streamflow (mm/d), meteorological forcing, and four ERA5-Land soil-moisture layers.
- `attributes/hysets/`: Caravan climate attributes, HydroATLAS attributes, and gauge metadata.
- `shapefiles/hysets/`: `.shp`, `.shx`, `.dbf`, and `.cpg`; no `.prj` in the local source.
- Non-HYSETS source groups: CAMELS, CAMELS-AUS, CAMELS-BR, CAMELS-CL, CAMELS-GB, and LAMAH.
- The three local HYSETS attribute tables contain no explicit dam/reservoir/regulation field.

## Purpose

This folder records a machine-readable inventory of the local Caravan_2025 source tree requested by the project user. The audit checks HYSETS file counts, schemas, streamflow coverage, core forcing completeness, attribute joins, boundary geometry/CRS, HYSETS–CAMELS overlap, and available external source groups.

The source data are not copied or modified. MD5 values in the inventory are fingerprints for local change detection, not cryptographic provenance or a substitute for SHA-256.

## Files

| File | Contents |
|---|---|
| `hysets_timeseries_files.csv` | One row per HYSETS CSV, including date range, streamflow missingness/gaps, 1981–2016 completeness, forcing completeness, schema, and MD5 |
| `hysets_timeseries_checksums.csv` | Compact per-file MD5 fingerprint manifest for local change detection |
| `hysets_timeseries_schemas.csv` | Distinct HYSETS column schemas and file counts |
| `hysets_attribute_files.csv` | Caravan, HydroATLAS, and other HYSETS attribute-file inventory |
| `hysets_attribute_join_audit.csv` | Attribute row/column counts and matches to local time-series IDs |
| `hysets_shapefile_audit.csv` | Boundary feature count, ID match, CRS declaration, validity, and geometry checks |
| `hysets_shapefile_files.csv` | Shapefile component inventory and MD5 |
| `hysets_camels_numeric_overlap.csv` | Exact station-number overlap between HYSETS and CAMELS |
| `hysets_camels_coordinate_overlap.csv` | Exact gauge-coordinate matches between HYSETS and CAMELS |
| `hysets_runoff_derived_attribute_candidates.csv` | Attribute names requiring streamflow-provenance review before pseudo-ungauged use |
| `external_source_inventory.csv` | Available CAMELS/CAMELS-AUS/CAMELS-BR/CAMELS-CL/CAMELS-GB/LAMAH file inventory |
| `sample_hysets_inventory.csv` | Variable and physical-range QC for 24 systematically sampled HYSETS files |
| `sample_hysets_variable_qc.csv` | Per-variable missingness and min/max for the sampled files |
| `variable_units.csv` | Variable/unit dictionary established from the local Caravan processing code |
| `hysets_record_coverage.csv` | First/last date, row count, schema width, and MD5 for every HYSETS CSV |
| `audit_summary.json` | Compact audit summary for programmatic use |

## Coverage results from the full file scan

- All 12,162 HYSETS files have 42 columns and 26,662 daily rows spanning 1951-01-01 to 2023-12-30.
- One common schema was found; there are no duplicate dates or missing calendar days.
- No negative streamflow values were found.
- 1,757 catchments have complete streamflow and core forcing in 1981–2016.
- 2,430 catchments have at least 90% streamflow completeness in 1981–2016.
- 3,188 catchments have no streamflow in 1981–2016.
- 97 catchments with complete 1981–2016 streamflow have a maximum gap longer than 30 days elsewhere in the record.
- The 24-file variable-QC sample has no negative precipitation, negative SWE, or soil-moisture values outside 0–1.

These are coverage and physical-range checks, not final cohort eligibility or scientific validation.

## Attribute, boundary, overlap, and external-source results

- Caravan attributes: 12,162 rows × 15 columns; HydroATLAS: 12,162 × 197; gauge metadata: 12,162 × 6.
- Combined unique attribute count: 216, including the shared `gauge_id` key.
- Shapefile: 12,162 valid, non-empty polygons with unique IDs matching all time-series files; no `.prj`/CRS.
- HYSETS–CAMELS overlap: 641 station numbers; the one exact coordinate match is the same catchment (`02430615`), giving a minimum HYSETS union of 642.
- CAMELS: 671 files, leaving 30 after exact ID/coordinate screening.
- External files: CAMELS-AUS 221, CAMELS-BR 870, CAMELS-CL 505, CAMELS-GB 671, LAMAH 859; 3,797 total across all six groups.
- No explicit regulation attribute was found. `run_mm_syr` is flagged for streamflow-provenance review.

## Unit metadata established from the local Caravan processing code

Source: `D:/Datasets/Caravan_2025/code/code/caravan_utils.py` and `Caravan_part2_local_postprocessing.ipynb`.

| Variable | Unit after Caravan processing |
|---|---|
| `streamflow` | mm/d, area-normalized observed discharge |
| `total_precipitation_sum` | mm/d |
| `potential_evaporation_sum_*` | mm/d |
| `temperature_2m_*` | degrees Celsius |
| `dewpoint_temperature_2m_*` | degrees Celsius |
| `snow_depth_water_equivalent_*` | mm |
| `surface_net_solar_radiation_*` | W/m2 |
| `surface_net_thermal_radiation_*` | W/m2 |
| `surface_pressure_*` | kPa |
| `u_component_of_wind_10m_*`, `v_component_of_wind_10m_*` | m/s |
| `volumetric_soil_water_layer_1_*` | m3/m3, 0–7 cm |
| `volumetric_soil_water_layer_2_*` | m3/m3, 7–28 cm |
| `volumetric_soil_water_layer_3_*` | m3/m3, 28–100 cm |
| `volumetric_soil_water_layer_4_*` | m3/m3, 100–289 cm |

Caravan aligns ERA5-Land aggregates to local gauge time before daily aggregation. Reanalysis availability latency still must be documented and enforced for issue-time prediction.

## Reproduce

From the project root:

```powershell
Rscript 02_scripts/21_audit_caravan_sources.R
Rscript 02_scripts/22_check_caravan_variables.R
```

To reuse a verified per-file scan checkpoint after a downstream failure:

```powershell
Rscript 02_scripts/21_audit_caravan_sources.R --resume-scan
```

To use another local source root:

```powershell
$env:CARAVAN_SOURCE_DIR = "D:/Datasets/Caravan_2025"
Rscript 02_scripts/21_audit_caravan_sources.R
Rscript 02_scripts/22_check_caravan_variables.R
```

## Interpretation limits

- Passing this inventory does not establish that catchments satisfy the revised cohort criteria.
- Complete 1981–2016 coverage is an audit measure, not a final eligibility decision.
- Exact ID and coordinate overlap are minimum overlap checks; near-duplicates and shared basins still require boundary/signature review.
- The local `code/LICENSE` applies to the code repository. It does not establish redistribution rights for all source datasets. Dataset-specific licence/info files were not found in the inspected tree and remain a provenance task.
- No event extraction, model fitting, spatial validation, or external prediction has been performed by this audit.
