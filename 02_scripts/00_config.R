# Authoritative project paths and parameters
# Toolkit 3.0 configuration. Edit this file instead of duplicating values in stages.

PROJECT_ROOT <- normalizePath(Sys.getenv("D2F_PROJECT_ROOT", unset = "."), mustWork = TRUE)

PATH_RAW_STREAMFLOW <- Sys.getenv(
  "HYSETS_STREAMFLOW_DIR",
  unset = file.path(PROJECT_ROOT, "01_data", "raw", "hysets_streamflow")
)
PATH_ATTRIBUTES <- file.path(PROJECT_ROOT, "01_data", "external", "hysets_attributes_caravan.csv")
PATH_STREAMFLOW_SUMMARY <- file.path(PROJECT_ROOT, "01_data", "processed", "hysets_streamflow_summary.csv")
PATH_STREAMFLOW_MATRIX <- file.path(PROJECT_ROOT, "01_data", "processed", "step01_q_1688_qdf.RData")

DIR_RESULTS_STEP02 <- file.path(PROJECT_ROOT, "03_results", "step02-d2f")
DIR_RESULTS_STEP03 <- file.path(PROJECT_ROOT, "03_results", "step03-attributes")
DIR_RESULTS_STEP04 <- file.path(PROJECT_ROOT, "03_results", "step04-robust-regression")
DIR_RESULTS_STEP05 <- file.path(PROJECT_ROOT, "03_results", "step05-knn")
DIR_RESULTS_STEP06 <- file.path(PROJECT_ROOT, "03_results", "step06-loco")
DIR_RESULTS_STEP07 <- file.path(PROJECT_ROOT, "03_results", "step07-gof")
DIR_RESULTS_TABLES <- file.path(PROJECT_ROOT, "03_results", "tables")
DIR_RENDERED <- file.path(PROJECT_ROOT, "03_results", "rendered")

PATH_D2F_RESULTS <- file.path(DIR_RESULTS_STEP02, "d2f_results.csv")
PATH_D2F_SUITABLE <- file.path(DIR_RESULTS_STEP02, "d2f_suitable.csv")
PATH_SELECTED_ATTRIBUTES <- file.path(DIR_RESULTS_STEP03, "selected_attributes.csv")

DIR_FIGURES_PUBLICATION <- file.path(PROJECT_ROOT, "04_figures", "publication")
DIR_FIGURES_WORKING <- file.path(PROJECT_ROOT, "04_figures", "working")
DIR_FIGURES_STEP04 <- file.path(PROJECT_ROOT, "04_figures", "step04-robust-regression")
DIR_FIGURES_STEP05 <- file.path(PROJECT_ROOT, "04_figures", "step05-knn")
DIR_FIGURES_STEP06 <- file.path(PROJECT_ROOT, "04_figures", "step06-loco")
DIR_FIGURES_STEP07 <- file.path(PROJECT_ROOT, "04_figures", "step07-gof")

# Canonical event extraction and catchment selection.
# Aligned with the submitted WRR manuscript: Q30 drought threshold and a
# 90-day drought-to-flood transition window. A rerun is required to verify
# that every saved output was produced with these exact settings.
DROUGHT_PERCENTILE <- 0.30
DROUGHT_MIN_DURATION <- 10L
FLOOD_PERCENTILE <- 0.40
FLOOD_LAG_DAYS <- 90L
MIN_PAIRS_CRITERION <- 15L
ACF_THRESHOLD <- 0.30
P_VALUE_THRESHOLD <- 0.15

# Hybrid k-NN search grid.
K_GRID <- 2:20
ALPHA_GRID <- seq(0.1, 0.9, by = 0.1)

# Step 7 goodness-of-fit reconstruction.
# These aliases intentionally match the canonical event definition above so
# both stages read one authoritative set of scientific settings.
GOF_DROUGHT_PERCENTILE <- DROUGHT_PERCENTILE
GOF_DROUGHT_MIN_DURATION <- DROUGHT_MIN_DURATION
GOF_FLOOD_PERCENTILE <- FLOOD_PERCENTILE
GOF_FLOOD_LAG_DAYS <- FLOOD_LAG_DAYS
GOF_ACF_THRESHOLD <- ACF_THRESHOLD
GOF_BOOTSTRAP <- 500L

# Stage-specific random seeds preserve existing behavior while providing one
# authoritative source for reproducibility.
SEED_D2F <- 4334L
SEED_ATTRIBUTES <- 1234L
SEED_MODELS <- 12345L
SEED_GOF <- 4334L
SEED_FIGURES <- 123L

ensure_dir <- function(path) {
  dir.create(path, recursive = TRUE, showWarnings = FALSE)
  invisible(path)
}

assert_file <- function(path, label = path) {
  if (!file.exists(path)) {
    stop(sprintf("Required file not found: %s (%s)", label, path), call. = FALSE)
  }
  invisible(path)
}
