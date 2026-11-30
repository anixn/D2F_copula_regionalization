#!/usr/bin/env Rscript

# Read-only inventory of the local Caravan_2025 source tree.
# Writes audit records to 03_results/data-audit/ and never modifies source data.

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

CARAVAN_SOURCE_DIR <- Sys.getenv(
  "CARAVAN_SOURCE_DIR",
  unset = "D:/Datasets/Caravan_2025"
)
if (!dir.exists(CARAVAN_SOURCE_DIR)) {
  stop("Caravan source directory not found: ", CARAVAN_SOURCE_DIR, call. = FALSE)
}

required_packages <- c("data.table", "sf", "jsonlite", "tools", "openssl")
missing_packages <- required_packages[!vapply(
  required_packages,
  requireNamespace,
  logical(1),
  quietly = TRUE
)]
if (length(missing_packages)) {
  stop("Missing R packages: ", paste(missing_packages, collapse = ", "), call. = FALSE)
}

library(data.table)

DIR_RESULTS_DATA_AUDIT <- file.path(PROJECT_ROOT, "03_results", "data-audit")
ensure_dir(DIR_RESULTS_DATA_AUDIT)

HYSETS_TS_DIR <- file.path(CARAVAN_SOURCE_DIR, "timeseries", "hysets")
HYSETS_ATTR_DIR <- file.path(CARAVAN_SOURCE_DIR, "attributes", "hysets")
HYSETS_SHAPE_DIR <- file.path(CARAVAN_SOURCE_DIR, "shapefiles", "hysets")

core_forcing <- c(
  "total_precipitation_sum",
  "temperature_2m_max",
  "temperature_2m_min",
  "temperature_2m_mean",
  "potential_evaporation_sum_ERA5_LAND",
  "potential_evaporation_sum_FAO_PENMAN_MONTEITH",
  "snow_depth_water_equivalent_mean",
  "surface_net_solar_radiation_mean",
  "surface_net_thermal_radiation_mean",
  "surface_pressure_mean",
  "u_component_of_wind_10m_mean",
  "v_component_of_wind_10m_mean",
  "dewpoint_temperature_2m_mean",
  paste0("volumetric_soil_water_layer_", 1:4, "_mean")
)

checksum_file <- function(path) {
  if (length(path) == 0L) return(character())
  unname(vapply(path, tools::md5sum, character(1)))
}

read_csv_header <- function(path) {
  header <- names(fread(path, nrows = 0L, showProgress = FALSE))
  list(path = path, columns = header)
}

file_metadata <- function(paths) {
  if (length(paths) == 0L) {
    return(data.table(
      path = character(), bytes = numeric(), modified = as.POSIXct(character()),
      md5 = character()
    ))
  }
  info <- file.info(paths)
  data.table(
    path = paths,
    bytes = as.numeric(info$size),
    modified = info$mtime,
    md5 = checksum_file(paths)
  )
}

args <- commandArgs(trailingOnly = TRUE)
resume_scan <- "--resume-scan" %in% args

cat("Auditing HYSETS time-series inventory...\n")
hysets_files <- sort(list.files(
  HYSETS_TS_DIR,
  pattern = "^hysets_.*\\.csv$",
  full.names = TRUE,
  ignore.case = TRUE
))
if (!length(hysets_files)) {
  stop("No HYSETS CSV files found.", call. = FALSE)
}

ids <- sub("^hysets_", "", tools::file_path_sans_ext(basename(hysets_files)))
if (anyDuplicated(ids)) {
  stop("Duplicate HYSETS station IDs found in filenames.", call. = FALSE)
}

checkpoint_path <- file.path(DIR_RESULTS_DATA_AUDIT, "hysets_timeseries_files.csv")
if (resume_scan) {
  if (!file.exists(checkpoint_path)) {
    stop("Cannot resume: checkpoint not found.", call. = FALSE)
  }
  series_inventory <- fread(checkpoint_path, showProgress = FALSE)
  checkpoint_ids <- series_inventory$gauge_id
  if (!setequal(checkpoint_ids, ids)) {
    stop("Cannot resume: checkpoint station IDs do not match the source directory.", call. = FALSE)
  }
  checkpoint <- series_inventory
  series_inventory <- checkpoint[match(ids, checkpoint$gauge_id)]
  column_sets <- lapply(series_inventory$columns, function(x) strsplit(x, "|", fixed = TRUE)[[1L]])
  expected_columns <- column_sets[[1L]]
  expected_window <- 13149L
  core_forcing <- c(
    "total_precipitation_sum",
    "temperature_2m_max",
    "temperature_2m_min",
    "temperature_2m_mean",
    "potential_evaporation_sum_ERA5_LAND",
    "potential_evaporation_sum_FAO_PENMAN_MONTEITH",
    "snow_depth_water_equivalent_mean",
    "surface_net_solar_radiation_mean",
    "surface_net_thermal_radiation_mean",
    "surface_pressure_mean",
    "u_component_of_wind_10m_mean",
    "v_component_of_wind_10m_mean",
    "dewpoint_temperature_2m_mean",
    paste0("volumetric_soil_water_layer_", 1:4, "_mean")
  )
  cat("Resumed from", nrow(series_inventory), "checkpointed file records.\n")
} else {
  series_inventory <- vector("list", length(hysets_files))
  column_sets <- list()
}
for (i in if (resume_scan) integer(0) else seq_along(hysets_files)) {
  header <- read_csv_header(hysets_files[i])
  column_sets[[i]] <- header$columns
  if (i == 1L) {
    expected_columns <- header$columns
    missing_core <- setdiff(core_forcing, expected_columns)
    if (length(missing_core)) {
      stop("Core forcing columns absent: ", paste(missing_core, collapse = ", "), call. = FALSE)
    }
    if (!"streamflow" %in% expected_columns) {
      stop("Streamflow column absent.", call. = FALSE)
    }
    if (!"date" %in% expected_columns) {
      stop("Date column absent.", call. = FALSE)
    }
  }

  df <- fread(
    hysets_files[i],
    select = c("date", "streamflow", core_forcing),
    showProgress = FALSE,
    colClasses = c(date = "Date")
  )
  df <- df[order(date), ]
  n_rows <- nrow(df)
  n_dates <- length(unique(df$date))
  expected_days <- as.integer(max(df$date) - min(df$date)) + 1L
  complete_q <- !is.na(df$streamflow)
  q_dates <- df$date[complete_q]
  q_max_gap <- if (sum(complete_q) >= 2L) {
    as.integer(max(diff(q_dates))) - 1L
  } else if (sum(complete_q) == 1L) {
    0L
  } else {
    NA_integer_
  }

  window_1981_2016 <- df[date >= as.Date("1981-01-01") & date <= as.Date("2016-12-31")]
  q_window <- window_1981_2016$streamflow
  expected_window <- 13149L
  complete_window <- sum(!is.na(q_window))
  forcing_complete_window <- sum(complete.cases(window_1981_2016))

  series_inventory[[i]] <- data.table(
    gauge_id = ids[i],
    source_file = hysets_files[i],
    rows = n_rows,
    unique_dates = n_dates,
    duplicate_dates = n_rows - n_dates,
    expected_days = expected_days,
    missing_calendar_days = expected_days - n_dates,
    date_min = min(df$date),
    date_max = max(df$date),
    streamflow_nonmissing = sum(complete_q),
    streamflow_missing = sum(!complete_q),
    streamflow_negative = sum(df$streamflow < 0, na.rm = TRUE),
    streamflow_min = suppressWarnings(min(df$streamflow, na.rm = TRUE)),
    streamflow_max = suppressWarnings(max(df$streamflow, na.rm = TRUE)),
    streamflow_first_date = if (length(q_dates)) min(q_dates) else as.Date(NA),
    streamflow_last_date = if (length(q_dates)) max(q_dates) else as.Date(NA),
    streamflow_max_gap_days = q_max_gap,
    q_1981_2016_nonmissing = complete_window,
    q_1981_2016_completeness = complete_window / expected_window,
    all_core_forcing_1981_2016_complete = forcing_complete_window,
    all_core_forcing_1981_2016_completeness = forcing_complete_window / nrow(window_1981_2016),
    columns = paste(header$columns, collapse = "|"),
    md5 = unname(tools::md5sum(hysets_files[i]))
  )
  if (i %% 500L == 0L) cat("  Processed", i, "of", length(hysets_files), "files\n")
}
if (!resume_scan) {
  series_inventory <- rbindlist(series_inventory, fill = TRUE)
}

# Checkpoint the expensive per-file scan before downstream audits. A later
# failure can then resume from these verified local records.
cat("Rechecking", length(hysets_files), "source-file fingerprints...\n")
flush.console()
current_checksums <- checksum_file(hysets_files)
checkpoint_checksums <- checksum_file(series_inventory$source_file)
if (!identical(current_checksums, checkpoint_checksums)) {
  stop("Cannot resume: source-file fingerprints differ from the checkpoint.", call. = FALSE)
}
cat("All source-file fingerprints match the checkpoint.\n")

fwrite(
  series_inventory,
  file.path(DIR_RESULTS_DATA_AUDIT, "hysets_timeseries_files.csv"),
  row.names = FALSE
)
fwrite(
  data.table(
    gauge_id = ids,
    source_file = hysets_files,
    md5 = current_checksums
  ),
  file.path(DIR_RESULTS_DATA_AUDIT, "hysets_timeseries_checksums.csv"),
  row.names = FALSE
)
cat("Checkpointed", nrow(series_inventory), "HYSETS file records.\n")

schema_mismatches <- vapply(seq_along(column_sets), function(i) {
  missing_columns <- setdiff(expected_columns, column_sets[[i]])
  extra_columns <- setdiff(column_sets[[i]], expected_columns)
  length(missing_columns) > 0L || length(extra_columns) > 0L
}, logical(1))
if (any(schema_mismatches)) {
  warning(sum(schema_mismatches), " files have a schema different from the first file; inspect hysets_timeseries_schemas.csv")
}

schema_keys <- vapply(column_sets, paste, character(1), collapse = "|")
schema_table <- data.table(
  column_signature = unique(schema_keys),
  file_count = as.integer(table(schema_keys))
)
schema_table[, column_signature_md5 := vapply(
  column_signature,
  function(x) paste(format(openssl::md5(charToRaw(x))), collapse = ""),
  character(1)
)]

attribute_files <- sort(list.files(
  HYSETS_ATTR_DIR,
  pattern = "^attributes_.*_hysets\\.csv$",
  full.names = TRUE
))
attribute_inventory <- vector("list", length(attribute_files))
for (i in seq_along(attribute_files)) {
  columns <- read_csv_header(attribute_files[i])$columns
  attr <- fread(attribute_files[i], showProgress = FALSE)
  attribute_inventory[[i]] <- data.table(
    source_file = attribute_files[i],
    rows = nrow(attr),
    columns = length(columns),
    gauge_id_present = "gauge_id" %in% columns,
    duplicate_gauge_ids = if ("gauge_id" %in% attr) sum(duplicated(attr$gauge_id)) else NA_integer_,
    column_names = paste(columns, collapse = "|"),
    md5 = unname(tools::md5sum(attribute_files[i]))
  )
}
attribute_inventory <- rbindlist(attribute_inventory, fill = TRUE)

caravan_attr <- fread(
  file.path(HYSETS_ATTR_DIR, "attributes_caravan_hysets.csv"),
  showProgress = FALSE
)
hydroatlas_attr <- fread(
  file.path(HYSETS_ATTR_DIR, "attributes_hydroatlas_hysets.csv"),
  showProgress = FALSE
)
other_attr <- fread(
  file.path(HYSETS_ATTR_DIR, "attributes_other_hysets.csv"),
  showProgress = FALSE
)

attribute_join_audit <- data.table(
  attribute_set = c("caravan", "hydroatlas", "other"),
  rows = c(nrow(caravan_attr), nrow(hydroatlas_attr), nrow(other_attr)),
  columns = c(ncol(caravan_attr), ncol(hydroatlas_attr), ncol(other_attr)),
  matched_timeseries_ids = c(
    sum(caravan_attr$gauge_id %in% paste0("hysets_", ids)),
    sum(hydroatlas_attr$gauge_id %in% paste0("hysets_", ids)),
    sum(other_attr$gauge_id %in% paste0("hysets_", ids))
  )
)

runoff_derived <- grep(
  "run|discharge|baseflow|q_|flow",
  names(hydroatlas_attr),
  value = TRUE,
  ignore.case = TRUE
)

cat("Auditing HYSETS shapefile and CRS...\n")
flush.console()
shape_path <- file.path(HYSETS_SHAPE_DIR, "hysets_basin_shapes.shp")
shapes <- sf::st_read(shape_path, quiet = TRUE)
shape_id_field <- if ("gauge_id" %in% names(shapes)) {
  "gauge_id"
} else {
  names(shapes)[1]
}
shape_audit <- data.table(
  features = nrow(shapes),
  id_field = shape_id_field,
  duplicate_ids = sum(duplicated(shapes[[shape_id_field]])),
  matched_timeseries_ids = sum(paste0("hysets_", ids) %in% shapes[[shape_id_field]]),
  prj_present = file.exists(file.path(HYSETS_SHAPE_DIR, "hysets_basin_shapes.prj")),
  raw_crs = sf::st_crs(shapes)$input,
  geometry_type = paste(unique(as.character(sf::st_geometry_type(shapes))), collapse = "|"),
  invalid_geometries = sum(!sf::st_is_valid(shapes)),
  empty_geometries = sum(sf::st_is_empty(shapes))
)
shape_files <- file_metadata(sort(list.files(
  HYSETS_SHAPE_DIR,
  pattern = "\\.(shp|shx|dbf|cpg|prj)$",
  full.names = TRUE,
  ignore.case = TRUE
)))

cat("Auditing HYSETS-CAMELS overlap...\n")
camels_ts_dir <- file.path(CARAVAN_SOURCE_DIR, "timeseries", "camels")
camels_files <- list.files(
  camels_ts_dir,
  pattern = "^camels_.*\\.csv$",
  full.names = FALSE,
  ignore.case = TRUE
)
camels_ids <- sub("^camels_", "", tools::file_path_sans_ext(camels_files))
numeric_overlap <- intersect(ids, camels_ids)

camels_attr_dir <- file.path(CARAVAN_SOURCE_DIR, "attributes", "camels")
camels_other <- fread(
  file.path(camels_attr_dir, "attributes_other_camels.csv"),
  showProgress = FALSE
)
coordinate_overlap <- merge(
  other_attr[, .(hysets_gauge_id = gauge_id, gauge_lat, gauge_lon, hysets_area = area)],
  camels_other[, .(camels_gauge_id = gauge_id, gauge_lat, gauge_lon, camels_area = area)],
  by = c("gauge_lat", "gauge_lon"),
  all = FALSE,
  allow.cartesian = TRUE,
  sort = FALSE
)
coordinate_overlap <- coordinate_overlap[, .(
  hysets_gauge_id,
  camels_gauge_id,
  gauge_lat,
  gauge_lon,
  hysets_area,
  camels_area
)]

cat("Auditing available external (non-HYSETS) source groups...\n")
source_groups <- c("camels", "camelsaus", "camelsbr", "camelscl", "camelsgb", "lamah")
external_inventory <- vector("list", length(source_groups))
for (i in seq_along(source_groups)) {
  group <- source_groups[i]
  ts_dir <- file.path(CARAVAN_SOURCE_DIR, "timeseries", group)
  attr_dir <- file.path(CARAVAN_SOURCE_DIR, "attributes", group)
  shape_dir <- file.path(CARAVAN_SOURCE_DIR, "shapefiles", group)
  ts_files <- list.files(
    ts_dir,
    pattern = paste0("^", group, "_.*\\.csv$"),
    full.names = TRUE,
    ignore.case = TRUE
  )
  attr_files <- list.files(
    attr_dir,
    pattern = paste0("^attributes_.*_", group, "\\.csv$"),
    full.names = TRUE,
    ignore.case = TRUE
  )
  shape_files_group <- list.files(
    shape_dir,
    pattern = "\\.(shp|shx|dbf|cpg|prj)$",
    full.names = TRUE,
    ignore.case = TRUE
  )
  other_path <- file.path(attr_dir, paste0("attributes_other_", group, ".csv"))
  other_group <- if (file.exists(other_path)) fread(other_path, showProgress = FALSE) else data.table()
  external_inventory[[i]] <- data.table(
    source_group = group,
    timeseries_files = length(ts_files),
    timeseries_bytes = if (length(ts_files)) sum(file.info(ts_files)$size) else 0,
    attribute_files = length(attr_files),
    shapefile_components = length(shape_files_group),
    prj_present = any(grepl("\\.prj$", shape_files_group, ignore.case = TRUE)),
    metadata_rows = nrow(other_group),
    exact_numeric_id_overlap_with_hysets = sum(
      sub(paste0("^", group, "_"), "", tools::file_path_sans_ext(basename(ts_files))) %in% ids
    )
  )
}
external_inventory <- rbindlist(external_inventory, fill = TRUE)

code_readme <- readLines(file.path(CARAVAN_SOURCE_DIR, "code", "README.md"), warn = FALSE)
caravan_release_note <- code_readme[grepl("zenodo|released|license|citation", code_readme, ignore.case = TRUE)]
code_license <- readLines(file.path(CARAVAN_SOURCE_DIR, "code", "LICENSE"), warn = FALSE)

provenance <- data.table(
  item = c(
    "source_root",
    "timeseries_directory",
    "attributes_directory",
    "shapefiles_directory",
    "code_directory",
    "code_license_first_line",
    "code_license_copyright",
    "caravan_release_reference",
    "audit_time",
    "r_version",
    "data_table_version",
    "sf_version",
    "scope_note"
  ),
  value = c(
    normalizePath(CARAVAN_SOURCE_DIR, mustWork = TRUE),
    normalizePath(HYSETS_TS_DIR, mustWork = TRUE),
    normalizePath(HYSETS_ATTR_DIR, mustWork = TRUE),
    normalizePath(HYSETS_SHAPE_DIR, mustWork = TRUE),
    normalizePath(file.path(CARAVAN_SOURCE_DIR, "code"), mustWork = TRUE),
    code_license[1],
    if (length(code_license) >= 3L) code_license[3] else "",
    paste(caravan_release_note, collapse = " "),
    format(Sys.time(), "%Y-%m-%d %H:%M:%S %Z"),
    as.character(getRversion()),
    as.character(packageVersion("data.table")),
    as.character(packageVersion("sf")),
    "The code licence does not establish data redistribution rights; source-data licence/info files were not found in the inspected tree."
  )
)

summary_metrics <- data.table(
  metric = c(
    "hysets_timeseries_files",
    "hysets_timeseries_bytes",
    "hysets_timeseries_coverage_manifest",
    "distinct_timeseries_schemas",
    "timeseries_columns",
    "hysets_with_1981_2016_complete_streamflow",
    "hysets_with_1981_2016_q_completeness_ge_90pct",
    "hysets_with_1981_2016_all_core_forcing_complete",
    "hysets_caravan_attribute_rows",
    "hysets_hydroatlas_attribute_rows",
    "hysets_hydroatlas_columns",
    "hysets_combined_attribute_columns",
    "hysets_other_attribute_rows",
    "shapefile_features",
    "shapefile_matched_timeseries_ids",
    "shapefile_prj_present",
    "hysets_camels_exact_numeric_id_overlap",
    "hysets_camels_exact_coordinate_overlap",
    "hysets_camels_union_overlap",
    "hysets_regulation_attribute_columns",
    "hysets_runoff_derived_attribute_candidates",
    "hysets_timeseries_schema_mismatches",
    "external_camels_remaining_after_exact_id_overlap",
    "external_camels_remaining_after_exact_id_and_coordinate_overlap"
  ),
  value = c(
    length(hysets_files),
    sum(file.info(hysets_files)$size),
    "03_results/data-audit/hysets_timeseries_checksums.csv",
    nrow(schema_table),
    length(expected_columns),
    sum(series_inventory$q_1981_2016_nonmissing == expected_window),
    sum(series_inventory$q_1981_2016_completeness >= 0.90),
    sum(series_inventory$all_core_forcing_1981_2016_complete == expected_window),
    nrow(caravan_attr),
    nrow(hydroatlas_attr),
    ncol(hydroatlas_attr),
    ncol(caravan_attr) + ncol(hydroatlas_attr) + ncol(other_attr) - 2L,
    nrow(other_attr),
    nrow(shapes),
    shape_audit$matched_timeseries_ids,
    shape_audit$prj_present,
    length(numeric_overlap),
    nrow(coordinate_overlap),
    length(unique(c(numeric_overlap, coordinate_overlap$hysets_gauge_id))),
    sum(grepl("dam|reserv|regulat", names(hydroatlas_attr), ignore.case = TRUE)) +
      sum(grepl("dam|reserv|regulat", names(other_attr), ignore.case = TRUE)) +
      sum(grepl("dam|reserv|regulat", names(caravan_attr), ignore.case = TRUE)),
    length(runoff_derived),
    sum(schema_mismatches),
    length(setdiff(camels_ids, ids)),
    length(setdiff(camels_ids, c(ids, coordinate_overlap$camels_gauge_id)))
  )
)

outputs <- list(
  provenance = provenance,
  summary_metrics = summary_metrics,
  hysets_timeseries_files = series_inventory,
  hysets_timeseries_schemas = schema_table,
  hysets_attribute_files = attribute_inventory,
  hysets_attribute_join_audit = attribute_join_audit,
  hysets_shapefile_audit = shape_audit,
  hysets_shapefile_files = shape_files,
  hysets_camels_numeric_overlap = data.table(station_id = numeric_overlap),
  hysets_camels_coordinate_overlap = coordinate_overlap,
  hysets_runoff_derived_attribute_candidates = data.table(attribute = runoff_derived),
  external_source_inventory = external_inventory
)

for (name in names(outputs)) {
  fwrite(
    outputs[[name]],
    file.path(DIR_RESULTS_DATA_AUDIT, paste0(name, ".csv")),
    row.names = FALSE
  )
}
jsonlite::write_json(
  outputs[c("provenance", "summary_metrics", "hysets_shapefile_audit", "external_source_inventory")],
  file.path(DIR_RESULTS_DATA_AUDIT, "audit_summary.json"),
  auto_unbox = TRUE,
  pretty = TRUE,
  na = "null",
  digits = NA
)

cat("\nAudit summary:\n")
print(summary_metrics, nrows = Inf)
cat("\nOutputs written to", DIR_RESULTS_DATA_AUDIT, "\n")
