.project_root <- if (file.exists("02_scripts/00_config.R")) normalizePath(".", mustWork=TRUE) else if (file.exists("../02_scripts/00_config.R")) normalizePath("..", mustWork=TRUE) else stop("Run from the project root or from 02_scripts/.", call.=FALSE)
Sys.setenv(D2F_PROJECT_ROOT = .project_root)
source(file.path(.project_root, "02_scripts", "00_config.R"))
ensure_dir(DIR_RESULTS_TABLES)
ensure_dir(DIR_FIGURES_WORKING)
rm(.project_root)

# Load required libraries
library(dplyr)
library(summarytools)
library(knitr)
library(kableExtra)
library(corrplot)
library(ggplot2)
library(gridExtra)

# Route incidental base-R graphics to a temporary PDF instead of creating
# an untracked Rplots.pdf in the project root.
options(device = function(...) grDevices::pdf(file = tempfile(fileext = ".pdf"), ...))

# Read the configured selected-attribute dataset
df <- read.csv(PATH_SELECTED_ATTRIBUTES, stringsAsFactors = FALSE)

# Identify numeric columns (exclude gaugeid as character identifier)
numeric_cols <- sapply(df, is.numeric)
df_numeric <- df[, numeric_cols]
cat("Dataset dimensions:", nrow(df), "catchments,", ncol(df_numeric), "attributes.\n")

# 1. Basic Descriptive Statistics Table (mean, sd, min, max, median) - Publication ready
desc_stats <- data.frame(
  Variable = names(df_numeric),
  n = sapply(df_numeric, function(x) sum(!is.na(x))),
  Mean = sapply(df_numeric, mean, na.rm = TRUE),
  SD = sapply(df_numeric, sd, na.rm = TRUE),
  Median = sapply(df_numeric, median, na.rm = TRUE),
  Min = sapply(df_numeric, min, na.rm = TRUE),
  Max = sapply(df_numeric, max, na.rm = TRUE)
) %>%
  mutate(across(where(is.numeric), ~ round(.x, 2)))

print("Descriptive Statistics Table:")
kable(desc_stats, caption = "Summary statistics of selected catchment attributes for regionalization in copula modeling.", digits = 2) %>%
  kable_styling(bootstrap_options = c("striped", "hover", "condensed"), full_width = FALSE) %>%
  save_kable(file.path(DIR_RESULTS_TABLES, "catchment_attributes_summary_table.html"))

# 2. Correlation Matrix Heatmap - Critical for multicollinearity in LogReg/k-NN models
cor_matrix <- cor(df_numeric, use = "complete.obs")
png(file.path(DIR_FIGURES_WORKING, "attribute_correlation_heatmap.png"), width = 1200, height = 1000, res = 150)
corrplot(cor_matrix, method = "color", type = "upper", order = "hclust",
         tl.cex = 0.7, tl.col = "black", addCoef.col = "black", number.cex = 0.6)
dev.off()

# 3. Distribution Plots for Key Attributes (e.g., area, aridity, savs*)
key_vars <- c("area", "aridity_ERA5_LAND", "pet_mm_s07", "run_mm_syr", "sgr_dk_sav")
plots <- list()
for(var in key_vars) {
  if(var %in% names(df_numeric)) {
    p <- ggplot(df_numeric, aes(x = .data[[var]])) +
      geom_histogram(bins = 30, fill = "steelblue", alpha = 0.7) +
      geom_density(color = "red", size = 1) +
      labs(title = paste("Distribution of", var), x = var, y = "Density") +
      theme_minimal()
    plots[[var]] <- p
  }
}
combined_plots <- gridExtra::arrangeGrob(grobs = plots, ncol = 3)

ggsave(file.path(DIR_FIGURES_WORKING, "attribute_distributions.png"), plot = combined_plots, width = 15, height = 10)

# 4. Boxplots by potential groups if applicable (e.g., if there's a region var; customize as needed)
# Assuming no grouping var; add if available: boxplot(area ~ group, data = df)

# 5. Outlier Detection using IQR method
outliers <- data.frame()
for(col in names(df_numeric)) {
  Q1 <- quantile(df_numeric[[col]], 0.25)
  Q3 <- quantile(df_numeric[[col]], 0.75)
  IQR_val <- Q3 - Q1
  lower <- Q1 - 1.5 * IQR_val
  upper <- Q3 + 1.5 * IQR_val
  n_out <- sum(df_numeric[[col]] < lower | df_numeric[[col]] > upper, na.rm = TRUE)
  outliers <- rbind(outliers, data.frame(Variable = col, Outliers = n_out))
}
print("Outliers per variable (IQR method):")
print(outliers)

# 6. Save comprehensive summary report as HTML/RMD output
dfSummary(df_numeric, plain.ascii = FALSE, style = "grid",
          graph.magnif = 0.75, valid.col = TRUE, na.col = TRUE, labels.col = TRUE) %>%
  print(method = 'browser', file = file.path(DIR_RESULTS_TABLES, "catchment_summary_report.html"))

# 7. Export cleaned summary CSV for paper tables
write.csv(summary(df), file.path(DIR_RESULTS_TABLES, "attribute_summary_statistics.csv"), row.names = FALSE)

cat("Summary tool complete. Key outputs:\n")
cat("- attribute_summary_statistics.csv (for tables)\n")
cat("- attribute_correlation_heatmap.png\n")
cat("- attribute_distributions.png\n")
cat("- catchment_attributes_summary_table.html\n")
cat("- catchment_summary_report.html\n")

# Advanced: VIF preview for regression prep (if copula theta available; extend as needed)
# vif_values <- vif(lm(runmmsyr ~ ., data = df_numeric))  # Example; adjust target var



# Numeric columns only
df_num <- df[sapply(df, is.numeric)]

# Compute summary dataframe
summary_df <- data.frame(
  Variable = names(df_num),
  Mean = colMeans(df_num, na.rm = TRUE),
  SD = apply(df_num, 2, sd, na.rm = TRUE),
  Q25 = apply(df_num, 2, quantile, 0.25, na.rm = TRUE),
  Median = apply(df_num, 2, quantile, 0.5, na.rm = TRUE),
  Q75 = apply(df_num, 2, quantile, 0.75, na.rm = TRUE),
  Min = apply(df_num, 2, min, na.rm = TRUE),
  Max = apply(df_num, 2, max, na.rm = TRUE)
) %>%
  mutate(across(where(is.numeric), ~round(.x, 3)))


write.csv(summary_df, file.path(DIR_RESULTS_TABLES, "attribute_summary_statistics.csv"), row.names = FALSE)
