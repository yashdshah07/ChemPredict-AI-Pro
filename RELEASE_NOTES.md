# ChemPredict AI Pro v1.0.0

**Frozen local release · December 16, 2026**

This local application evaluates monthly US chemical producer price index forecasts against persistence and historical-only models.

All five development milestones and the independent technical audit are complete. The project owner personally approved the dashboard design, layout, visual identity and user experience, reviewed and accepted the scientific limitations, and authorized the local release. The project is accepted as an AI-assisted retrospective ML research application for portfolio use. The independent scientific assessment remains **CONDITIONALLY APPROVED**. Full point-in-time certification is outside this acceptance. No further development is required for v1.0.0. Future changes require separate version authorization.

## Completed milestones

1. Acquired six feeds, froze source hashes and defined availability rules.
2. Validated candidate models, locked E08 and evaluated matched monthly forecasts.
3. Verified ablations, uncertainty estimates and additive SHAP explanations.
4. Delivered six read-only dashboard sections with interactive charts and CSV downloads.
5. Reproduced results in isolation and documented evidence and limitations.

The [independent audit](reports/independent_final_audit.md) corrected GPR availability labels, early preview reporting, export identification and incomplete-file handling. The target, protocol, selection and research outputs remain unchanged.

## Verified results

January 2022 through June 2026 · 54 matched months · 16 configurations · 864 predictions.

|Model|MAE, points|RMSE, points|MAE reduction vs persistence|Direction|
|---|---:|---:|---:|---:|
|E01 Persistence|12.479|16.271|0.00%|0.0%|
|E06 Ridge|9.665|12.432|22.55%|74.1%|
|E08 Random Forest|10.703|13.822|14.23%|66.7%|
|E10 XGBoost|11.823|14.829|5.26%|68.5%|

**E08 remains the validation-selected model.** E06 recorded the lowest historical holdout MAE among the ten primary configurations. The five Ridge omissions and one delay check were ineligible for selection. Reductions measure mean absolute error alone. Direction compares up, down or unchanged with the latest known index value. Unchanged predictions count only against unchanged outcomes. Persistence always predicts unchanged and the holdout had no ties.

## Interpretation

The evaluation is approximately point-in-time. Reconstructed pre-2016 histories and early GPR observations can introduce revision-related hindsight. The four augmented families had lower historical MAE, but evidence for lasting gains remains inconclusive after accounting for multiple comparisons. The nominal 80% validation band covered 41/54 outcomes (75.9%). Selection reused calibration data. Coverage is not guaranteed.

The experimental January 2027 early preview of 319.788 points was issued December 16, 2026 using completed observations only. Month-end performance does not validate that timing. WPU0614 measures the US Basic Organic Chemicals Producer Price Index (1982 = 100, unadjusted). It cannot estimate Indian chemical purchase prices. This AI-assisted project demonstrates a research workflow. Independent proficiency requires personal demonstration.

## Verification and use

Ruff and 42 tests passed. The audit recovered 67/67 source files from the network after rejecting a wrong-date response and retrying in isolation. Seven regenerated outputs matched byte for byte. Its cached run with the original 33 tests took 32.26 seconds with 456,343,552 bytes peak RSS (456 MB). This timing is specific to the tested machine. The project release tag is v1.0.0. The internal Python package metadata stays at 0.1.0 because the pre-scoring selection fingerprint covers uv.lock.

With Python 3.12, uv, Make and OpenMP available, run from the repository root.

```sh
make setup
make all test verify
make dashboard
```

For existing verified outputs use only `make dashboard`. See [README](README.md) for bootstrap and recovery. For an independent implementation use only [comparison_package](comparison_package/README.md), record exposure to prior results and freeze independent choices before scoring. No transfer was made.

## Publication considerations

This is a local release only. No software license was selected. Before any public distribution obtain the owner's authorization, determine software licensing, review dependency notices, and confirm redistribution and attribution terms for source data and derived displays including screenshots, CSV exports and GPR modifications. See [source credits and terms](DATA_SOURCES.md). Raw data and trained objects remain excluded. Keep results private until independent comparison choices are frozen. No local release blocker remains.
