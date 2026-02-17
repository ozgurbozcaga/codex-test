# Install required R packages for this repository.

required_packages <- c(
  "tidyverse",
  "data.table",
  "fixest",
  "modelsummary",
  "broom",
  "sandwich",
  "lmtest",
  "here"
)

installed <- rownames(installed.packages())
missing <- setdiff(required_packages, installed)

if (length(missing) > 0) {
  install.packages(missing, repos = "https://cloud.r-project.org")
}

installed_after <- rownames(installed.packages())
still_missing <- setdiff(required_packages, installed_after)

if (length(still_missing) > 0) {
  stop(
    paste0(
      "R package installation incomplete. Missing: ",
      paste(still_missing, collapse = ", ")
    )
  )
}

cat("R package setup complete.\n")
