# ChemPredict AI Pro

A local research dashboard for forecasting the **US basic organic chemicals producer price index** one calendar month ahead. The study asks whether oil, natural gas, USD/INR and geopolitical risk improve forecasts beyond the benchmark's own history. This is an AI-assisted reference implementation for educational research. It makes no estimate of an Indian business's purchase costs.

![Monthly market overview](docs/screenshots/overview.png)

## What the study found

The validation-selected Random Forest reduced mean absolute error by **14.23%** relative to persistence over 54 months from January 2022 through June 2026. The paired block bootstrap range for the difference spans zero. The evidence for a durable gain is inconclusive.

|Model|MAE, points|RMSE, points|Direction|
|---|---:|---:|---:|
|Persistence E01|12.479|16.271|0.0%|
|Selected forest E08|10.703|13.822|66.7%|
|Augmented Ridge E06|9.665|12.432|74.1%|

Direction compares signs relative to the latest known print. Persistence always predicts unchanged. The holdout had no exact ties. Ridge led the primary methods on test. Its advantage over history alone disappeared with a further month of input delay. The selected forest stays fixed. [Read the full results](EXPERIMENTS.md) and [limitations](reports/limitations.md).

## Run locally

Use the repository root and a POSIX shell with Make. Tested on Apple Silicon with 16 GiB, Python 3.12.16 and an existing OpenMP runtime for XGBoost. Ensure libomp is available on macOS. No GPU, account or API key required. With uv on PATH, start at make setup. Otherwise bootstrap locally.

```sh
python3 -m venv .bootstrap
.bootstrap/bin/python -m pip install uv==0.13.16
make setup
make all
make test verify
make dashboard
```

Open [localhost:8501](http://localhost:8501). With saved artifacts already present, use only `make dashboard`. Stop the local server with Control-C. The app displays the frozen December 16, 2026 snapshot. The January 2027 preview has an earlier cutoff than the month-end backtest. The nominal 80% error band covered 75.9% of test outcomes. It does not establish a calibrated interval for this preview.

|Command|Action|
|---|---|
|`make setup`|Sync uv.lock to .venv including notebook kernel and tests|
|`make collect` or `make restore`|Reuse the local snapshot or obtain dated public responses and vintage batches|
|`make validate features`|Check raw hashes and schemas, generate monthly matrices, vintage labels and feature audits|
|`make eda`|Build training-only tables and artifacts/history.html. Open notebooks/training.ipynb with the .venv kernel in a notebook editor|
|`make train`|Repeat validation search and check the committed selection lock|
|`make backtest`|Run locked monthly refits and write artifacts/backtest.csv and metrics.csv|
|`make explain report`|Build preview models, SHAP contributions, comparisons and reports|
|`make all`|Execute all research stages in order. This intentionally refits models|
|`make test verify`|Run Ruff, pytest and check the seven reference outputs on the tested stack|
|`make dashboard`|Start the read-only Streamlit UI|

For a separate browser check with local Chrome installed and the server running, use `uv run --no-project --python 3.12 --with playwright==1.66.0 python tests/browser_smoke.py` (or the bootstrapped uv path). This refreshes [desktop and mobile captures](docs/screenshots). The test suite skips data-dependent tests before the pipeline is built. A full verification requires zero skips.

## Reproduction contract

[Source notes](DATA_SOURCES.md) credit BLS, EIA and the Federal Reserve Board via FRED and ALFRED, and Caldara and Iacoviello for GPR. The 67 source files are excluded from Git. [Retrieval metadata](retrieval.json) records original URLs, timestamps and hashes. On a fresh checkout the recovery path fetches five ALFRED exports dated December 16, 2026 and the authors' pinned GPR files. It preserves responses, restores FRED header names and decimal formatting and requires exact [snapshot hashes](snapshot.json). Two simultaneous requests at most. Allow several minutes on first run. If a source changes, keep the original cache and investigate before starting a separate version. Never relax the lock to obtain matching scores.

[Protocol 1](EXPERIMENT_PROTOCOL.md) uses the previous month's end as the forecast origin. Most origins have the PPI from two observation months before the target. ALFRED vintages capture publication delays and revisions. Earlier training histories and pre-archive GPR validation are reconstructed, so the study is only approximately point-in-time. No test tuning. See [architecture](ARCHITECTURE.md), [comparison contract](COMPARISON.md), [technical audit](reports/audit.md) and [handoff](PROGRESS.md).
