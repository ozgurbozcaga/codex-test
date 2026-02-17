"""Small OLS smoke regression for quick sanity checks."""

from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm


def project_root() -> Path:
    """Return the repository root from this file location."""
    return Path(__file__).resolve().parents[2]


def main() -> None:
    root = project_root()

    # Deterministic seed for reproducibility.
    np.random.seed(42)

    n = 100
    x = np.random.normal(size=n)
    epsilon = np.random.normal(size=n)
    y = 2 + 3 * x + epsilon

    df = pd.DataFrame({"Y": y, "X": x})

    x_design = sm.add_constant(df["X"])
    model = sm.OLS(df["Y"], x_design).fit()

    print(model.summary())

    # Save a compact coefficient table to outputs/tables.
    tables_dir = root / "outputs" / "tables"
    tables_dir.mkdir(parents=True, exist_ok=True)
    coef_table = pd.DataFrame(
        {
            "term": model.params.index,
            "estimate": model.params.values,
            "std_error": model.bse.values,
            "p_value": model.pvalues.values,
        }
    )
    coef_table.to_csv(tables_dir / "py_test_regression_coefs.csv", index=False)


if __name__ == "__main__":
    main()
