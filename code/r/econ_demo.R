# Econometrics demo in R:
# 1) Simulate panel data
# 2) Estimate a fixed-effects model with fixest
# 3) Print model summary
# 4) Save tidy coefficients and a simple figure

# -----------------------------
# Load required packages
# -----------------------------
required_pkgs <- c("fixest", "broom", "here", "ggplot2")
for (pkg in required_pkgs) {
  if (!requireNamespace(pkg, quietly = TRUE)) {
    stop(
      paste0("Package '", pkg, "' is required. ",
             "Install with: Rscript environment/r_packages.R")
    )
  }
}

library(fixest)
library(broom)
library(here)
library(ggplot2)

# -----------------------------
# Reproducible random seed
# Keep this seed aligned with code/python/econ_demo.py.
# -----------------------------
set.seed(123)

# -----------------------------
# Resolve project paths from repository root
# -----------------------------
root_dir <- here::here()
tables_dir <- file.path(root_dir, "outputs", "tables")
figures_dir <- file.path(root_dir, "outputs", "figures")
dir.create(tables_dir, showWarnings = FALSE, recursive = TRUE)
dir.create(figures_dir, showWarnings = FALSE, recursive = TRUE)

# -----------------------------
# Define panel structure
# -----------------------------
countries <- c("USA", "Canada", "Germany", "Japan", "UK")
years <- 2018:2024
cities <- c("City1", "City2", "City3")

# Create one row per country-city-year
panel_df <- expand.grid(
  country = countries,
  city = cities,
  year = years,
  KEEP.OUT.ATTRS = FALSE,
  stringsAsFactors = FALSE
)

# -----------------------------
# Simulate explanatory variables
# -----------------------------
n <- nrow(panel_df)
panel_df$x1 <- rnorm(n, mean = 10, sd = 2.5)
panel_df$x2 <- rnorm(n, mean = 5, sd = 1.5)

# Country and year fixed effects used in data generation
country_fe <- c(
  USA = 1.8,
  Canada = 1.1,
  Germany = 1.5,
  Japan = 0.9,
  UK = 1.3
)
year_fe <- c(
  `2018` = -0.4,
  `2019` = -0.2,
  `2020` = -0.1,
  `2021` = 0.1,
  `2022` = 0.25,
  `2023` = 0.4,
  `2024` = 0.55
)

# Add noise term
noise <- rnorm(n, mean = 0, sd = 1)

# Generate y using a linear model with FE + noise
panel_df$y <- 1.2 +
  0.8 * panel_df$x1 -
  0.4 * panel_df$x2 +
  country_fe[panel_df$country] +
  year_fe[as.character(panel_df$year)] +
  noise

# Convert FE variables to factors
panel_df$country <- as.factor(panel_df$country)
panel_df$year <- as.factor(panel_df$year)

# -----------------------------
# Estimate fixed-effects model
# Assumption (brief): conditional on FE and covariates,
# remaining error is mean independent.
# -----------------------------
model_fe <- feols(y ~ x1 + x2 | country + year, data = panel_df)

# Print regression summary to terminal with country-clustered SE
model_sum <- summary(model_fe, vcov = ~country)
print(model_sum)

# Build tidy coefficient table
coef_table <- tidy(model_sum)

# Save output table
write.csv(coef_table, file = file.path(tables_dir, "r_coefs.csv"), row.names = FALSE)

# Save a simple figure
plot_obj <- ggplot(panel_df, aes(x = x1, y = y)) +
  geom_point(alpha = 0.6) +
  geom_smooth(method = "lm", se = FALSE, color = "red") +
  labs(title = "Simulated Data: y vs x1", x = "x1", y = "y") +
  theme_minimal()

ggsave(
  filename = file.path(figures_dir, "r_plot.png"),
  plot = plot_obj,
  width = 8,
  height = 5,
  dpi = 150
)

cat("\nSaved outputs to outputs/tables and outputs/figures\n")
