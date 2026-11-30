.project_root <- if (file.exists("02_scripts/00_config.R")) normalizePath(".", mustWork=TRUE) else if (file.exists("../02_scripts/00_config.R")) normalizePath("..", mustWork=TRUE) else stop("Run from the project root or from 02_scripts/.", call.=FALSE)
Sys.setenv(D2F_PROJECT_ROOT = .project_root)
source(file.path(.project_root, "02_scripts", "00_config.R"))
ensure_dir(DIR_FIGURES_WORKING)
rm(.project_root)

library(tidyverse)
d2f <- read_csv(PATH_D2F_SUITABLE)

# P1: Distribution of D2F pair counts and dependence
svg(filename = file.path(DIR_FIGURES_WORKING, "copula_summary_boxplots.svg"), width = 5, height = 10)
boxplot(d2f[,2:4], col = c("red", "yellow", "green")) # plot d2f and pairs
box(); grid()
dev.off()

svg(filename = file.path(DIR_FIGURES_WORKING, "copula_pair_count_histogram.svg"), width = 5, height = 4)
hist(d2f$n_D2F_pairs, breaks = 10)
grid(); box()
dev.off()

# P3: Copula-family distribution and bar positions
counts <- table(d2f$copula_family)
svg(filename = file.path(DIR_FIGURES_WORKING, "copula_family_distribution.svg"), width = 5, height = 4)
bp <- barplot(counts,
              col    = c("#A8C5DA", "#F4A582", "#A8D5A2"),
              ylim   = c(0, max(counts) * 1.15),  # headroom for labels
              border = "white",
              xlab   = "Copula Family Distribution",
              ylab   = "Number of Basins",
              main   = "Copula Family Distribution")

# Add counts on top
text(x   = bp,
     y   = counts + max(counts) * 0.02,  # small offset above bar
     labels = counts,
     cex    = 0.9,
     font   = 2)  # bold
dev.off()


# P2: Histogram of tau with rho and dependence_direction
svg(filename = file.path(DIR_FIGURES_WORKING, "copula_tau_by_family.svg"), width = 12, height = 5)
rho <- as.factor(d2f$copula_family)
copula_colors <- c(
  "Clayton" = "#5D9C59",
  "Frank"   = "#3B5BA5",
  "Gumbel"  = "#D73027"
)

barplot(d2f$tau, col = copula_colors[rho])
dev.off()
