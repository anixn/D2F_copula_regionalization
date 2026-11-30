.project_root <- if (file.exists("02_scripts/00_config.R")) normalizePath(".", mustWork=TRUE) else if (file.exists("../02_scripts/00_config.R")) normalizePath("..", mustWork=TRUE) else stop("Run from the project root or from 02_scripts/.", call.=FALSE)
Sys.setenv(D2F_PROJECT_ROOT = .project_root)
source(file.path(.project_root, "02_scripts", "00_config.R"))
ensure_dir(DIR_FIGURES_PUBLICATION)
rm(.project_root)

library(ggplot2)
library(sf)
library(ggspatial)
library(dplyr)
library(rnaturalearth)
library(rnaturalearthdata)
library(grid)
library(tidyverse)

set.seed(SEED_FIGURES)
n <- 1688


hyset <- read_csv(PATH_D2F_RESULTS)
hyset_att <- read_csv(PATH_ATTRIBUTES)

index <- which(gsub("hysets_","",hyset_att$gauge_id) %in% hyset$Basin_ID)

data <- data.frame(lon = hyset_att$gauge_lon[index],
                   lat = hyset_att$gauge_lat[index],
                   chosen = hyset$include
)

points_sf <- st_as_sf(data, coords = c("lon", "lat"), crs = 4326)

na_map <- ne_countries(country = c("United States of America", "Canada"), returnclass = "sf") |>
  st_make_valid()

graticule <- st_graticule(
  lon = seq(-170, -60, by = 20),
  lat = seq(15, 85, by = 10),
  crs = st_crs(4326)
)

crs_map <- st_crs("ESRI:102008")


points_other  <- points_sf %>% filter(chosen == FALSE)
points_chosen <- points_sf %>% filter(chosen == TRUE)

p <- ggplot() +
  geom_sf(data = na_map, fill = "grey92", color = "grey45", linewidth = 0.25) +
  geom_sf(data = graticule, color = "grey75", linetype = "dashed", linewidth = 0.25) +
  geom_sf(
    data = points_other,
    aes(color = "Other points"),
    size = 2,
    stroke = 0.5,
    shape = 21,
    fill = "#cacaca77",
    alpha = 0.8
  ) +
  geom_sf(
    data = points_chosen,
    shape = 21,
    fill = "#c4270085",
    # color = "black",
    stroke = 0.5,
    size = 2.8,
    alpha = 0.8
  ) +
  scale_color_manual(
    values = c(
      "Other points" = "#888787",
      "Chosen points" = "#000000"
    ),
    name = "Point type"
  ) +
  annotation_north_arrow(
    location = "tl",
    which_north = "true",
    style = north_arrow_fancy_orienteering,
    pad_x = unit(0.5, "cm"),
    pad_y = unit(0.5, "cm")
  ) +
  coord_sf(
    crs = crs_map,
    xlim = c(-170, -40),
    ylim = c(20, 85),
    expand = FALSE,
    default_crs = st_crs(4326)
  ) +
  labs(title = "") +
  theme_minimal(base_size = 11) +
  theme(
    panel.grid = element_blank(),
    axis.title = element_blank(),
    axis.text = element_blank(),
    axis.ticks = element_blank(),
    legend.position = "bottom",
    plot.title = element_text(face = "bold", hjust = 0.5)
  )

print(p)

ggsave(file.path(DIR_FIGURES_PUBLICATION, "fig_03_study_area.png"), width = 10, height = 10, dpi = 300)
ggsave(file.path(DIR_FIGURES_PUBLICATION, "fig_03_study_area.svg"), width = 10, height = 10, dpi = 300)
