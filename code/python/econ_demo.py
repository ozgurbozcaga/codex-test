"""Simple econometrics demo: simulate panel data, run FE regression, save outputs."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf


def project_root() -> Path:
    """Return the repository root from this file location."""
    return Path(__file__).resolve().parents[2]


def main() -> None:
    root = project_root()

    # Use a fixed random seed so results are reproducible.
    # Keep this seed aligned with code/r/econ_demo.R.
    rng = np.random.default_rng(123)

    # Define panel structure.
    countries = ["USA", "Canada", "Germany", "Japan", "Brazil"]
    years = list(range(2018, 2025))  # 2018-2024 inclusive
    cities = ["CityA", "CityB", "CityC"]  # 3 cities per country

    # Country and year effects used in data generation.
    country_effects = {
        "USA": 2.0,
        "Canada": 1.2,
        "Germany": 1.6,
        "Japan": 1.0,
        "Brazil": 0.6,
    }
    year_effects = {
        2018: -0.5,
        2019: -0.2,
        2020: -0.1,
        2021: 0.1,
        2022: 0.3,
        2023: 0.45,
        2024: 0.6,
    }

    # Build one observation for each country-city-year combination.
    rows = []
    for country in countries:
        for city in cities:
            city_effect = rng.normal(0.0, 0.25)
            for year in years:
                x1 = rng.normal(10.0, 2.5)
                x2 = rng.normal(5.0, 1.5)
                noise = rng.normal(0.0, 1.0)

                # True data-generating process.
                y = (
                    1.5
                    + 0.8 * x1
                    - 0.4 * x2
                    + country_effects[country]
                    + year_effects[year]
                    + city_effect
                    + noise
                )

                rows.append(
                    {
                        "country": country,
                        "city": city,
                        "year": year,
                        "x1": x1,
                        "x2": x2,
                        "y": y,
                    }
                )

    df = pd.DataFrame(rows)

    # Estimate: y ~ x1 + x2 + country FE + year FE.
    # C(country) and C(year) create dummy variables (fixed effects).
    model = smf.ols("y ~ x1 + x2 + C(country) + C(year)", data=df)

    # Cluster standard errors at the country level.
    # Assumption (brief): observations may be correlated within country but
    # independent across countries.
    results = model.fit(cov_type="cluster", cov_kwds={"groups": df["country"]})

    # Print full regression summary to terminal.
    print(results.summary())

    # Create output folders if they do not already exist.
    tables_dir = root / "outputs" / "tables"
    figures_dir = root / "outputs" / "figures"
    tables_dir.mkdir(parents=True, exist_ok=True)
    figures_dir.mkdir(parents=True, exist_ok=True)

    # Save a tidy coefficient table.
    coefs = pd.DataFrame(
        {
            "term": results.params.index,
            "estimate": results.params.values,
            "std_error": results.bse.values,
            "t_value": results.tvalues.values,
            "p_value": results.pvalues.values,
        }
    )
    coefs.to_csv(tables_dir / "py_coefs.csv", index=False)

    # Create a simple scatter plot of y vs x1 with a linear trend line.
    plt.figure(figsize=(8, 5))
    plt.scatter(df["x1"], df["y"], alpha=0.7, edgecolor="none", label="Observations")

    slope, intercept = np.polyfit(df["x1"], df["y"], 1)
    x_line = np.linspace(df["x1"].min(), df["x1"].max(), 100)
    y_line = intercept + slope * x_line
    plt.plot(x_line, y_line, color="red", linewidth=2, label="Linear trend")

    plt.title("Simulated Data: y vs x1")
    plt.xlabel("x1")
    plt.ylabel("y")
    plt.legend()
    plt.tight_layout()
    plt.savefig(figures_dir / "py_plot.png", dpi=150)
    plt.close()


if __name__ == "__main__":
    main()
