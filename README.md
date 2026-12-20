# ChemPredict AI Pro

**[v1.0.0](RELEASE_NOTES.md) · Frozen local research release**

Do oil prices, natural gas, USD/INR and geopolitical risk help forecast next month's US basic organic chemicals producer price index beyond its own history? This AI-assisted Streamlit application compares monthly forecasts and lets readers inspect input timing, errors and model explanations.

![Monthly market overview](docs/screenshots/overview.png)

## Historical results

January 2022 through June 2026 covered 54 matched months. Across 16 configurations the study produced 864 forecasts.

|Model|MAE, points|RMSE, points|MAE reduction vs persistence|Direction|
|---|---:|---:|---:|---:|
|E01 Persistence|12.479|16.271|0.00%|0.0%|
|E06 Ridge|9.665|12.432|22.55%|74.1%|
|E08 Random Forest|10.703|13.822|14.23%|66.7%|
|E10 XGBoost|11.823|14.829|5.26%|68.5%|

**E08 remains the validation-selected model.** E06 recorded the lowest historical holdout MAE among the ten primary configurations. The five Ridge omissions and one delay check were ineligible for selection. Reductions measure mean absolute error alone. Direction compares up, down or unchanged with the latest known index value. Unchanged predictions count only against unchanged outcomes. Persistence always predicts unchanged and the holdout had no ties.

[All 16 configurations](reports/performance.md) · [Independent audit](reports/independent_final_audit.md) · [Acceptance checklist](reports/acceptance_checklist.md)

## Architecture and methodology

```mermaid
flowchart LR
    A[FRED and ALFRED] --> C[Checked local snapshots]
    B[GPR archives] --> C
    C --> D[Monthly vintages and eligible labels]
    D --> E[Expanding validation]
    E --> F[Frozen selection]
    F --> G[Monthly refits and evaluation]
    F --> H[Early preview and SHAP]
    G --> I[Saved result tables]
    H --> I
    I --> J[Read-only Streamlit dashboard]
```

Python 3.12, pandas, NumPy and PyArrow handle time series and local storage. Scikit-learn and XGBoost fit the models on CPU. SHAP explains predictions, Plotly renders charts and Streamlit reads saved outputs. The uv lock, Ruff and pytest support reproducibility.

- **Sources.** BLS WPU0614, EIA Brent, WTI and Henry Hub, and Federal Reserve INR per USD come through FRED and ALFRED. Caldara and Iacoviello supply the global GPR index. See the [source register](DATA_SOURCES.md).
- **Timing.** At month-end, forecast the following calendar month with released labels only. Use completed market months with at least 15 observations and buffer GPR by another month. Refit preprocessing and estimators on expanding windows.
- **Selection.** Validation spans February 2016 through October 2021. Freeze minimum-MAE choices before testing. Compare carry-forward and seasonal baselines with historical and augmented OLS, Ridge, forest and boosting models. Use paired six-month block resampling for exploratory comparisons.
- **Explanations.** Preview SHAP values use transformed training data for Ridge and tree path frequencies for the forest and boosting. Signed contributions reconcile to predictions with the latest print held fixed. Global importance averages absolute contributions across training rows. Neither measure establishes cause. [SHAP report](reports/explainability.md)

![Historical model performance](docs/screenshots/performance.png)

[All six sections and mobile captures](reports/dashboard_review.md)

## Scientific limits and AI assistance

The evaluation is approximately point-in-time. Reconstructed pre-2016 histories and early GPR observations can introduce revision-related hindsight. The four augmented families had lower historical MAE, but evidence for lasting gains remains inconclusive after accounting for multiple comparisons. The nominal 80% validation band covered 41/54 outcomes (75.9%). Selection reused calibration data. Coverage is not guaranteed.

The experimental January 2027 early preview of 319.788 points was issued December 16, 2026 using completed observations only. Month-end performance does not validate that timing. WPU0614 measures the US Basic Organic Chemicals Producer Price Index (1982 = 100, unadjusted). It cannot estimate Indian chemical purchase prices. This AI-assisted project demonstrates a research workflow. Independent proficiency requires personal demonstration.

An AI coding agent generated and ran the implementation. See [verified portfolio wording](reports/resume_claims_verified.md) and [limitations](reports/limitations.md).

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

For a separate browser check with local Chrome installed and the server running, use `uv run --no-project --python 3.12 --with playwright==1.66.0 python tests/browser_smoke.py` (or the bootstrapped uv path). This refreshes [desktop and mobile captures](docs/screenshots). The full suite has 42 tests. The independent audit verified 67/67 raw checksums and 7/7 deterministic outputs. Its cached pipeline with the original tests took 32.26 seconds and peaked at 456 MB RSS. The test suite skips data-dependent tests before the pipeline is built. A full verification requires zero skips.

## Reproduction contract

[Source notes](DATA_SOURCES.md) credit BLS, EIA and the Federal Reserve Board via FRED and ALFRED, and Caldara and Iacoviello for GPR. The 67 source files are excluded from Git. [Retrieval metadata](retrieval.json) records original URLs, timestamps and hashes. On a fresh checkout the recovery path fetches five ALFRED exports dated December 16, 2026 and the authors' pinned GPR files. It preserves responses, restores FRED header names and decimal formatting and requires exact [snapshot hashes](snapshot.json). Two simultaneous requests at most. Allow several minutes on first run. If a source changes, keep the original cache and investigate before starting a separate version. Never relax the lock to obtain matching scores.

[Protocol 1](EXPERIMENT_PROTOCOL.md) uses the previous month's end as the forecast origin. Most origins have the PPI from two observation months before the target. ALFRED vintages capture publication delays and revisions. Earlier training histories and pre-archive GPR validation are reconstructed, so the study is only approximately point-in-time. No test tuning. See [architecture](ARCHITECTURE.md), [comparison contract](COMPARISON.md), [technical audit](reports/independent_final_audit.md) and [handoff](PROGRESS.md).
