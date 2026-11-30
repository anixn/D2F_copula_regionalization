#!/usr/bin/env Rscript

.project_root <- if (file.exists("02_scripts/00_config.R")) normalizePath(".", mustWork=TRUE) else if (file.exists("../02_scripts/00_config.R")) normalizePath("..", mustWork=TRUE) else stop("Run from the project root or from 02_scripts/.", call.=FALSE)
Sys.setenv(D2F_PROJECT_ROOT = .project_root)
source(file.path(.project_root, "02_scripts", "00_config.R"))
rm(.project_root)

args <- commandArgs(trailingOnly = TRUE)
check_only <- "--check" %in% args
from_stage <- 1L
to_stage <- 7L

if ("--from" %in% args) {
  i <- match("--from", args)
  from_stage <- as.integer(args[i + 1L])
}
if ("--to" %in% args) {
  i <- match("--to", args)
  to_stage <- as.integer(args[i + 1L])
}
if (is.na(from_stage) || is.na(to_stage) || from_stage > to_stage) {
  stop("Invalid --from/--to range.", call. = FALSE)
}

step04_outputs <- function(family) {
  key <- tolower(family)
  c(
    file.path(DIR_RESULTS_STEP04, sprintf("%s_model.rds", key)),
    file.path(DIR_RESULTS_STEP04, sprintf("%s_coefficients.csv", key)),
    file.path(DIR_RESULTS_STEP04, sprintf("%s_predictions.csv", key)),
    file.path(DIR_RESULTS_STEP04, sprintf("%s_diagnostics.csv", key))
  )
}

step05_outputs <- function(family) {
  key <- tolower(family)
  c(
    file.path(DIR_RESULTS_STEP05, sprintf("%s_grid_search.csv", key)),
    file.path(DIR_RESULTS_STEP05, sprintf("%s_loocv.csv", key)),
    file.path(DIR_RESULTS_STEP05, sprintf("%s_predictions.csv", key)),
    file.path(DIR_RESULTS_STEP05, sprintf("%s_diagnostics.csv", key))
  )
}

step06_outputs <- function(family) {
  key <- tolower(family)
  c(
    file.path(DIR_RESULTS_STEP06, sprintf("%s_all_predictions.csv", key)),
    file.path(DIR_RESULTS_STEP06, sprintf("%s_cluster_metrics.csv", key)),
    file.path(DIR_RESULTS_STEP06, sprintf("%s_cluster_summary.csv", key)),
    file.path(DIR_RESULTS_STEP06, sprintf("%s_overall_metrics.csv", key))
  )
}

stages <- list(
  list(id = 1L, script = "01_prepare_streamflow.Rmd",
       inputs = PATH_RAW_STREAMFLOW,
       outputs = c(PATH_STREAMFLOW_SUMMARY, PATH_STREAMFLOW_MATRIX)),
  list(id = 2L, script = "02_diagnose_d2f.Rmd",
       inputs = PATH_STREAMFLOW_MATRIX,
       outputs = c(PATH_D2F_RESULTS, PATH_D2F_SUITABLE)),
  list(id = 3L, script = "03_select_attributes.Rmd",
       inputs = c(PATH_D2F_SUITABLE, PATH_ATTRIBUTES),
       outputs = PATH_SELECTED_ATTRIBUTES),
  list(id = 4L, script = c("04a_robust_regression_gumbel.Rmd", "04b_robust_regression_frank.Rmd", "04c_robust_regression_clayton.Rmd"),
       inputs = c(PATH_D2F_SUITABLE, PATH_SELECTED_ATTRIBUTES),
       outputs = step04_outputs(c("Gumbel", "Frank", "Clayton"))),
  list(id = 5L, script = c("05a_knn_gumbel.Rmd", "05b_knn_clayton.Rmd", "05c_knn_frank.Rmd"),
       inputs = c(PATH_D2F_SUITABLE, PATH_SELECTED_ATTRIBUTES),
       outputs = step05_outputs(c("Gumbel", "Frank", "Clayton"))),
  list(id = 6L, script = c("06a_loco_gumbel.Rmd", "06b_loco_clayton.Rmd", "06c_loco_frank.Rmd"),
       inputs = c(PATH_D2F_SUITABLE, PATH_SELECTED_ATTRIBUTES, PATH_ATTRIBUTES),
       outputs = step06_outputs(c("Gumbel", "Frank", "Clayton"))),
  list(id = 7L, script = "07_copula_gof.Rmd",
       inputs = c(PATH_STREAMFLOW_MATRIX, PATH_D2F_SUITABLE),
       outputs = c(file.path(DIR_RESULTS_STEP07, "copula_gof_all_basins.csv"),
                   file.path(DIR_RESULTS_STEP07, "copula_gof_summary.csv"),
                   file.path(DIR_FIGURES_STEP07, "copula_gof_adequacy.png")))
)

selected <- Filter(function(stage) stage$id >= from_stage && stage$id <= to_stage, stages)
if (!length(selected)) stop("No stages selected.", call. = FALSE)

if (!check_only) ensure_dir(DIR_RENDERED)
for (stage in selected) {
  scripts <- file.path(PROJECT_ROOT, "02_scripts", stage$script)
  missing_scripts <- scripts[!file.exists(scripts)]
  if (length(missing_scripts)) {
    stop("Missing stage script(s): ", paste(missing_scripts, collapse = ", "), call. = FALSE)
  }

  missing_inputs <- stage$inputs[!file.exists(stage$inputs)]
  if (length(missing_inputs)) {
    stop(
      sprintf("Stage %d is blocked. Missing input(s):\n%s", stage$id,
              paste(missing_inputs, collapse = "\n")),
      call. = FALSE
    )
  }

  cat(sprintf("Stage %d: %d input(s) found; %d script(s) found.\n",
              stage$id, length(stage$inputs), length(scripts)))

  if (check_only) {
    existing <- sum(file.exists(stage$outputs))
    cat(sprintf("  Check only: %d/%d declared output(s) currently exist.\n",
                existing, length(stage$outputs)))
    next
  }

  for (script in scripts) {
    cat(sprintf("  Rendering %s\n", basename(script)))
    rmarkdown::render(
      input_file = script,
      output_file = paste0(tools::file_path_sans_ext(basename(script)), ".html"),
      output_dir = DIR_RENDERED,
      knit_root_dir = PROJECT_ROOT,
      envir = new.env(parent = globalenv()),
      quiet = TRUE
    )
  }

  missing_outputs <- stage$outputs[!file.exists(stage$outputs)]
  if (length(missing_outputs)) {
    stop(
      sprintf("Stage %d rendered but expected output(s) are missing:\n%s",
              stage$id, paste(missing_outputs, collapse = "\n")),
      call. = FALSE
    )
  }
  cat(sprintf("  Stage %d output gate passed.\n", stage$id))
}

cat(if (check_only) "Check-only run completed.\n" else "Selected stages completed.\n")
