# Econometrics Project Template

Reusable, runnable template for econometrics work across Python, R, and Stata.

## Project structure

- `data_raw/`: immutable source data (do not edit in place)
- `data_clean/`: cleaned/derived datasets
- `code/python/`: Python scripts
- `code/r/`: R scripts
- `code/stata/`: Stata scripts
- `outputs/tables/`: generated tables
- `outputs/figures/`: generated figures
- `reports/`: report outputs and notes
- `environment/`: environment setup files

## Python setup (WSL + .venv)

From the project root:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r environment/requirements.txt
```

Run demos:

```bash
.venv/bin/python code/python/smoke_test.py
.venv/bin/python code/python/econ_demo.py
.venv/bin/python code/python/test_regression.py
```

## R setup

Install required R packages from the project root:

```bash
Rscript environment/r_packages.R
```

Run R demo:

```bash
Rscript code/r/econ_demo.R
```

## Outputs

All generated artifacts should be written only to:

- `outputs/tables/`
- `outputs/figures/`

Scripts in this repo create these folders automatically if needed.

## Recommended VS Code + Codex workflow (WSL)

1. Open the folder in VS Code using WSL.
2. Create/activate `.venv` and install `environment/requirements.txt`.
3. Run scripts from project root so relative tooling behavior is consistent.
4. Ask Codex to keep scripts reproducible (fixed seeds, explicit paths, deterministic outputs).
5. Keep generated artifacts in `outputs/` and commit only source code/docs.
