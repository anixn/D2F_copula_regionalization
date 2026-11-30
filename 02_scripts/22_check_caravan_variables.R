#!/usr/bin/env Rscript

# Focused variable-level QC for the local Caravan/HYSETS source tree.
# This is a source audit, not cohort selection or event extraction.

.project_root <- if (file.exists("02_scripts/00_config.R")) {
  normalizePath(".", mustWork = TRUE)
} else if (file.exists("../02_scripts/00_config.R")) {
  normalizePath("..", mustWork = TRUE)
} else {
  stop("Run from the project root or from 02_scripts/.", call. = FALSE)
}
Sys.setenv(D2F_PROJECT_ROOT = .project_root)
source(file.path(.project_root, "02_scripts", "00_config.R"))
rm(.project_root)

CARAVAN_SOURCE_DIR <- Sys.getenv("CARAVAN_SOURCE_DIR", unset = "D:/Datasets/Caravan_2025")
if (!dir.exists(CARAVAN_SOURCE_DIR)) {
  stop("Caravan source directory not found: ", CARAVAN_SOURCE_DIR, call. = FALSE)
}
library(data.table)

DIR_RESULTS_DATA_AUDIT <- file.path(PROJECT_ROOT, "03_results", "data-audit")
ensure_dir(DIR_RESULTS_DATA_AUDIT)

hysets_ts_dir <- file.path(CARAVAN_SOURCE_DIR, "timeseries", "hysets")
hysets_files <- sort(list.files(
  hysets_ts_dir,
  pattern = "^hysets_.*\\.csv$",
  full.names = TRUE,
  ignore.case = TRUE
))
if (!length(hysets_files)) stop("No HYSETS files found.", call. = FALSE)

# Systematic sample spread across the alphabetically sorted station files.
sample_indices <- unique(c(
  round(seq(1, length(hysets_files), length.out = 24L)),
  length(hysets_files)
))
sample_files <- hysets_files[sample_indices]
sample_ids <- sub("^hysets_", "", tools::file_path_sans_ext(basename(sample_files)))

variable_units <- data.table(
  variable = c(
    "date",
    "total_precipitation_sum",
    "temperature_2m_max",
    "temperature_2m_min",
    "temperature_2m_mean",
    "dewpoint_temperature_2m_max",
    "dewpoint_temperature_2m_min",
    "dewpoint_temperature_2m_mean",
    "potential_evaporation_sum_ERA5_LAND",
    "potential_evaporation_sum_FAO_PENMAN_MONTEITH",
    "snow_depth_water_equivalent_max",
    "snow_depth_water_equivalent_mean",
    "snow_depth_water_equivalent_min",
    "surface_net_solar_radiation_mean",
    "surface_net_thermal_radiation_mean",
    "surface_pressure_mean",
    "u_component_of_wind_10m_mean",
    "v_component_of_wind_10m_mean",
    "streamflow",
    paste0("volumetric_soil_water_layer_", 1:4, "_mean")
  ),
  unit = c(
    "date",
    "mm/d",
    rep("degrees C", 6L),
    rep("mm/d", 2L),
    rep("mm", 3L),
    rep("W/m2", 2L),
    "kPa",
    rep("m/s", 2L),
    "mm/d",
    rep("m3/m3", 4L)
  )
)
source_columns <- names(fread(sample_files[1], nrows = 0L, showProgress = FALSE))
stopifnot(
  nrow(variable_units) == length(variable_units$unit),
  !anyDuplicated(variable_units$variable),
  all(variable_units$variable %in% source_columns),
  "streamflow" %in% variable_units$variable
)

cat("Checking", length(sample_files), "systematically sampled HYSETS files...\n")
sample_inventory <- vector("list", length(sample_files))
variable_qc <- vector("list", length(sample_files))

for (i in seq_along(sample_files)) {
  df <- fread(
    sample_files[i],
    colClasses = c(date = "Date"),
    showProgress = FALSE
  )
  df <- df[order(date), ]
  window <- df[date >= as.Date("1981-01-01") & date <= as.Date("2016-12-31")]
  sample_inventory[[i]] <- data.table(
    gauge_id = sample_ids[i],
    source_file = sample_files[i],
    rows = nrow(df),
    date_min = min(df$date),
    date_max = max(df$date),
    duplicate_dates = sum(duplicated(df$date)),
    missing_calendar_days = as.integer(max(df$date) - min(df$date)) + 1L - length(unique(df$date)),
    q_rows_1981_2016 = sum(!is.na(window$streamflow)),
    q_completeness_1981_2016 = sum(!is.na(window$streamflow)) / 13149,
    q_negative = sum(df$streamflow < 0, na.rm = TRUE),
    p_negative = sum(df$total_precipitation_sum < 0, na.rm = TRUE),
    swe_negative = sum(df$snow_depth_water_equivalent_mean < 0, na.rm = TRUE),
    soil_layer1_out_of_0_1 = sum(
      df$volumetric_soil_water_layer_1_mean < 0 |
        df$volumetric_soil_water_layer_1_mean > 1,
      na.rm = TRUE
    ),
    soil_layer4_out_of_0_1 = sum(
      df$volumetric_soil_water_layer_4_mean < 0 |
        df$volumetric_soil_water_layer_4_mean > 1,
      na.rm = TRUE
    ),
    md5 = unname(tools::md5sum(sample_files[i]))
  )

  variables <- setdiff(variable_units$variable, "date")
  variable_qc[[i]] <- data.table(
    gauge_id = sample_ids[i],
    variable = variables,
    nonmissing_all = vapply(variables, function(x) sum(!is.na(df[[x]])), integer(1)),
    missing_all = vapply(variables, function(x) sum(is.na(df[[x]])), integer(1)),
    nonmissing_1981_2016 = vapply(variables, function(x) sum(!is.na(window[[x]])), integer(1)),
    missing_1981_2016 = vapply(variables, function(x) sum(is.na(window[[x]])), integer(1)),
    min_all = vapply(variables, function(x) suppressWarnings(min(df[[x]], na.rm = TRUE)), numeric(1)),
    max_all = vapply(variables, function(x) suppressWarnings(max(df[[x]], na.rm = TRUE)), numeric(1))
  )
  if (i %% 6L == 0L) cat("  Processed", i, "of", length(sample_files), "sample files\n")
}

sample_inventory <- rbindlist(sample_inventory)
variable_qc <- rbindlist(variable_qc)
variable_qc <- merge(variable_qc, variable_units, by = "variable", all.x = TRUE)

fwrite(variable_units, file.path(DIR_RESULTS_DATA_AUDIT, "variable_units.csv"), row.names = FALSE)

# Full record coverage is audited cheaply from the first and last lines without
# loading all variables into memory.
coverage_checks <- vector("list", length(hysets_files))
for (i in seq_along(hysets_files)) {
  con <- file(hysets_files[i], open = "rt")
  header <- readLines(con, n = 1L, warn = FALSE)
  first_data <- readLines(con, n = 1L, warn = FALSE)
  lines <- readLines(con, warn = FALSE)
  last_data <- if (length(lines)) tail(lines, 1L) else first_data
  close(con)

  date_value <- function(line) {
    as.Date(sub(",.*$", "", line))
  }
  coverage_checks[[i]] <- data.table(
    gauge_id = sub("^hysets_", "", tools::file_path_sans_ext(basename(hysets_files[i]))),
    source_file = hysets_files[i],
    first_date = date_value(first_data),
    last_date = date_value(last_data),
    data_rows = length(lines) + 1L,
    header_columns = length(strsplit(header, ",", fixed = TRUE)[[1L]]) + 1L,
    md5 = unname(tools::md5sum(hysets_files[i]))
  )
}
coverage_checks <- rbindlist(coverage_checks)

fwrite(sample_inventory, file.path(DIR_RESULTS_DATA_AUDIT, "sample_hysets_inventory.csv"), row.names = FALSE)
fwrite(variable_qc, file.path(DIR_RESULTS_DATA_AUDIT, "sample_hysets_variable_qc.csv"), row.names = FALSE)
fwrite(variable_units, file.path(DIR_RESULTS_DATA_AUDIT, "variable_units.csv"), row.names = FALSE)
fwrite(coverage_checks, file.path(DIR_RESULTS_DATA_AUDIT, "hysets_record_coverage.csv"), row.names = FALSE)

cat("\nSample summary:\n")
print(sample_inventory[, .(
  sampled_files = .N,
  complete_1981_2016 = sum(q_completeness_1981_2016 == 1),
  q_completeness_min = min(q_completeness_1981_2016),
  q_completeness_max = max(q_completeness_1981_2016),
  files_with_negative_precipitation = sum(p_negative > 0),
  files_with_negative_swe = sum(swe_negative > 0),
  files_with_soil_out_of_0_1 = sum(soil_layer1_out_of_0_1 > 0 | soil_layer4_out_of_0_1 > 0)
)])

cat("\nRecord-range summary:\n")
print(coverage_checks[, .(
  files = .N,
  earliest_first_date = min(first_date),
  latest_first_date = max(first_date),
  earliest_last_date = min(last_date),
  latest_last_date = max(last_date),
  complete_1951_2024 = sum(first_date <= as.Date("1951-01-01") & last_date >= as.Date("2024-12-31"))
)])

cat("\nFull-coverage validation:\n")
validation_passed <- all(c(
  nrow(coverage_checks) == length(hysets_files),
  all(coverage_checks$header_columns == 42L),
  all(coverage_checks$data_rows == 26662L),
  all(coverage_checks$first_date == as.Date("1951-01-01")),
  all(coverage_checks$last_date == as.Date("2023-12-30")),
  nrow(variable_units) == 23L,
  !anyDuplicated(variable_units$variable)
))
stopifnot(
  nrow(coverage_checks) == length(hysets_files),
  all(coverage_checks$header_columns == 42L),
  all(coverage_checks$data_rows == 26662L),
  all(coverage_checks$first_date == as.Date("1951-01-01")),
  all(coverage_checks$last_date == as.Date("2023-12-30")),
  validation_passed
)

cat("\nOutputs written to", DIR_RESULTS_DATA_AUDIT, "\n")
