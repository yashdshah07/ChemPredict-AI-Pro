# Original milestone 5 audit • 16 December 2026

Historical run only. The [independent audit](independent_final_audit.md) supersedes these timings and counts for release reporting. See [v1.0.0](../RELEASE_NOTES.md) for final acceptance and limitations.

**Verdict** — Local research implementation passed. Interpretation remains conditional on the stated historical availability assumptions. No production deployment, commercial validation or authorization to publish.

|Gate|Verification performed|Evidence|
|---|---|---|
|Isolation|Empty Pro directory, independent Git history, no remote. No Learning Edition access. No tracked raw snapshots, user paths, credentials found by targeted checks, virtual environments or fitted joblib files.|.gitignore, git log, PROGRESS.md|
|Data|Six official histories, 55 ALFRED batches (131 issue dates each series), six authors' annual archives. Checked date order, numeric schema, missingness, vintage bounds and SHA-256. Negative WTI daily prices retained.|[Register](../DATA_SOURCES.md), [quality](quality.md), retrieval.json, data/interim/inventory.json|
|Time|Inspection of the December 2025 origin found September 2025 was the last print. As-of checks compare each training label to the matching PPI vintage. Simulated future changes, wrong publication dates and wrong forecast month tested.|tests/test_data.py, tests/test_integration.py and data/interim/release_bounds.csv|
|Development|Only February 2016–October 2021 targets for validation. 30 candidate configurations including baselines. Selection committed at 3ae5dec before scoring. Frozen model and design hashes retained.|[Trials](validation_trials.csv), selection.json and EXPERIMENT_PROTOCOL.md|
|Holdout|All 16 runs on 54 matched dates each. Labels admitted monthly from issue vintages. Forecast tables regenerated, compared by hash. Bias, lag-one correlation, regime MAE, sensitivity, paired resampling, empirical coverage measured.|[Scores](performance.md), artifacts/backtest.csv, pairs.csv and regimes.csv under artifacts|
|Explanations|Validated local and training-set SHAP additivity to 0.001 points and reloaded three serialized estimators. The early preview is outside the test.|[SHAP](explainability.md), tests/test_artifacts.py|
|Presentation|Six views rendered, three nonempty CSV downloads verified in isolated Chrome. Desktop and mobile screenshots, AppTest navigation. No training imports in dashboard.|[Captures](../docs/screenshots), tests/browser_smoke.py, tests/test_dashboard.py|
|Reproduction|New directory and Python 3.12.16 venv from uv.lock. 84 packages compatible. Recovered five series from dated ALFRED responses, GPR and six GPR archives from a pinned commit. Reused the original 55 verified ALFRED vintage batches. No processed data, fitted models or forecast tables copied into the replay.|artifacts/replay/setup.log, replay.log and final.log in artifacts/replay, [output digests](replay.sha256)|
|Hardware|Darwin arm64, M5, 16 GiB. Two-thread limits, one forest worker. Timed restore + all + test took 120.75 s, maximum RSS 473,628,672 bytes. Final cached-input all + test + verify took 32.05 s, maximum RSS 446,988,288 bytes. No swaps reported.|Local /usr/bin/time -l logs|
|Quality|Ruff lint and format passed across 20 Python files. Final pytest 33 passed, zero failures or skips. All seven output digests matched. Timings excluded from byte checks.|make test verify, artifacts/replay/final.log|

### Boundaries

The validation GPR series uses reconstructed observations. The PPI, FX and energy pre-2016 feature rows are also reconstructed. Exact publication times are incomplete. The archive bounds establish what was recorded by a date, with separate proxy flags. The evidence supports a retrospective comparison and cannot guarantee future gains, interval coverage or commercial relevance. See [limitations](limitations.md).

A complete network-only redownload of all 55 vintage batches was not repeated during the independent replay. All batches were fetched from ALFRED in the initial build. Cross-platform bit identity, unattended updates, other browser engines and other machines were not tested. No dependency vulnerability audit or legal clearance is implied by the environment checks. The reference digests are strict on the tested software and hardware. Investigate discrepancies before changing any lock.

### Review trail

- [Training-period EDA](eda.md), [experiment interpretation](../EXPERIMENTS.md), [comparison rules](../COMPARISON.md)
- [Résumé evidence](resume_claims.md) and [interview preparation](interview.md)
- [Reproduction instructions](../README.md) and [development log](../PROGRESS.md)
