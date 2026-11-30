.project_root <- if (file.exists("02_scripts/00_config.R")) normalizePath(".", mustWork=TRUE) else if (file.exists("../02_scripts/00_config.R")) normalizePath("..", mustWork=TRUE) else stop("Run from the project root or from 02_scripts/.", call.=FALSE)
Sys.setenv(D2F_PROJECT_ROOT = .project_root)
source(file.path(.project_root, "02_scripts", "00_config.R"))
ensure_dir(DIR_FIGURES_PUBLICATION)
rm(.project_root)

# ============================================================================
# FINAL: Publication‑quality contour plots (many lines) for Clayton, Gumbel, Frank
# using empirical theta from CSV + quantile‑based contour breaks
# ============================================================================

library(copula)
library(ggplot2)
library(patchwork)
library(dplyr)
library(readr)

# ------------------------------
# 1. Read data and compute median theta
# ------------------------------
df <- read_csv(PATH_D2F_SUITABLE)

clayton_theta <- df %>%
  filter(copula_family == "Clayton", theta_clayton > 0) %>%
  pull(theta_clayton) %>%
  median(na.rm = TRUE)

gumbel_theta <- df %>%
  filter(copula_family == "Gumbel", theta_gumbel >= 1) %>%
  pull(theta_gumbel) %>%
  median(na.rm = TRUE)

frank_theta <- df %>%
  filter(copula_family == "Frank") %>%
  pull(theta_frank) %>%
  median(na.rm = TRUE)

# ------------------------------
# 2. Compute Kendall's tau
# ------------------------------
tau_clayton <- clayton_theta / (clayton_theta + 2)
tau_gumbel  <- 1 - 1 / gumbel_theta
tau_frank   <- tau(frankCopula(frank_theta))

# ------------------------------
# 3. Grid
# ------------------------------
grid_size <- 200
u <- seq(0.001, 0.999, length.out = grid_size)
v <- seq(0.001, 0.999, length.out = grid_size)
grid <- expand.grid(u = u, v = v)

get_density <- function(cop) {
  z <- dCopula(as.matrix(grid), copula = cop)
  z[z < 1e-8] <- 1e-8
  data.frame(u = grid$u, v = grid$v, z = z)
}

d_clayton <- get_density(claytonCopula(clayton_theta))
d_gumbel  <- get_density(gumbelCopula(gumbel_theta))
d_frank   <- get_density(frankCopula(frank_theta))

# ------------------------------
# 4. Plot function (UPDATED)
# ------------------------------
plot_copula <- function(data, title, theta_val, tau_val, label_text, label_pos) {

  breaks <- quantile(data$z,
                     probs = seq(0.05, 0.95, length.out = 25),
                     na.rm = TRUE)

  ggplot(data, aes(u, v, z = z)) +
    geom_contour(breaks = unique(breaks),
                 color = "#c00000",
                 linewidth = 0.4) +

    annotate("text",
             x = label_pos[1],
             y = label_pos[2],
             label = label_text,
             size = 3.5,
             fontface = "italic") +

    labs(
      title = paste0(title,
                     " (θ = ", round(theta_val, 2),
                     ", τ = ", round(tau_val, 2), ")"),
      x = expression(italic(u)),
      y = expression(italic(v))
    ) +

    coord_fixed(xlim = c(0,1), ylim = c(0,1)) +

    scale_x_continuous(breaks = seq(0,1,0.2)) +
    scale_y_continuous(breaks = seq(0,1,0.2)) +


  theme_classic(base_size = 12) +
  theme(
    plot.title = element_text(hjust = 0.5, face = "bold"),
    axis.title = element_text(face = "italic", size = 12),
    axis.text  = element_text(size = 11, color = "black"),
    axis.ticks = element_line(linewidth = 0.6),
    axis.ticks.length = unit(0.25, "cm"),
    panel.border = element_rect(fill = NA, colour = "black", linewidth = 0.6)
  )
}

# ------------------------------
# 5. Generate plots
# ------------------------------
p1 <- plot_copula(d_clayton, "Clayton", clayton_theta, tau_clayton,
                  "Lower-tail dependence", c(0.7, -0.01))

p2 <- plot_copula(d_frank, "Frank", frank_theta, tau_frank,
                  "Negative symmetric dependence", c(0.3, 1.01))

p3 <- plot_copula(d_gumbel, "Gumbel", gumbel_theta, tau_gumbel,
                  "Upper-tail dependence", c(0.3, 1.01))

# ------------------------------
# 6. Combine
# ------------------------------
final_plot <- (p1 + p2 + p3) +
  plot_annotation(
    theme = theme(plot.title = element_text(hjust = 0.5, face = "bold", size = 15))
  )

print(final_plot)


ggsave(file.path(DIR_FIGURES_PUBLICATION, "fig_01_copula_contour.pdf"),
       final_plot, width = 12, height = 4.5)
ggsave(file.path(DIR_FIGURES_PUBLICATION, "fig_01_copula_contour.png"),
       final_plot, width = 12, height = 4.5, dpi = 300)
ggsave(file.path(DIR_FIGURES_PUBLICATION, "fig_01_copula_contour.svg"),
       final_plot, width = 12, height = 4.5)
