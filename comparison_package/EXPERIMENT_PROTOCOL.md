# Independent comparison • Protocol 1

This results-free extract preserves the frozen timing, model families, search space and scoring rules. The feature construction and fitted choices are intentionally withheld. Record independently chosen inputs and transformations before scoring. Report any design differences. Identical conditions alone cannot establish an identical implementation.

## Calendar and availability

Use the monthly US BLS basic organic chemicals commodity PPI, WPU0614, unadjusted index points with 1982 = 100. For target month M, issue at the end of preceding calendar month t in US Eastern time. The forecast is for M, generally two observations past the last PPI. Exclude t observations. Read the t month-end ALFRED vintage through t−1, taking the most recent released PPI even during delays. Use unweighted monthly means with at least 15 nonmissing daily observations. Keep actual calendar gaps and negative values. Never use a future fill or treat a sparse month as a change endpoint.

For GPR take the latest archive named by the end of t−1, restricting observations through t−2. February 2022 is absent. Use the previous eligible version. A filename is a vintage label. Access by issue is assumed. Before the first eligible archive, use the October 2021 archive with the same observation cap. For pre-January 2016 issues use the January 2016 ALFRED column with the normal cap. Flag these reconstructed rows. Later revisions and the 2021 GPR method can affect development. Preserve observation month, vintage, issue, estimated availability and known publication separately. Leave unknown publications null. Historical reconstruction is approximate.

|Stage|Target months inclusive|Truth or issuance|
|---|---|---|
|Initial estimation pool|May 2008–January 2016|Admit only labels available at each issue|
|Expanding validation|February 2016–October 2021|November 30, 2021 WPU0614 vintage for scoring|
|Unscored gap|November–December 2021|Eligible for subsequent training after release|
|Locked test|January 2022–June 2026|December 16, 2026 snapshot for scoring|
|Optional experimental preview|January 2027|December 16, 2026 retrieval, same observation caps, no December inputs, outside test|

Keep historical input rows as of their own issues. Refit monthly on all earlier target rows starting May 2008 with nonmissing WPU0614 labels in that refit's issue vintage. Past test labels become eligible only after release. Use fold training medians for missing features and training-only standardization for linear estimators. Never train on later evaluation truth. Record any prior exposure to outcomes or results. Freeze configurations, validation choices and hashes in version control before test scoring. No retrospective reselection.

## Comparison and metrics

E01 carries the latest print and E02 repeats M from the prior year. Compare history alone to history plus external indicators for OLS E03/04, Ridge E05/06, Random Forest E07/08 and XGBoost E09/10. Use the grids in experiment.yaml. Use 64 forest trees and a minimum leaf size of four, 60 histogram boosting trees and learning rate 0.05. Compare change from last print converted to level and direct level, in that order. Minimize validation MAE per ID, preserving grid order on ties. Select among primary IDs by validation MAE then ID. Optional A01–05 each omit one external series from the fixed augmented Ridge in sources.yaml order. S01 delays external observation cutoffs one more month for that same specification. None of these six diagnostics enters selection. Seed 42. Limit CPU threads to two.

For each model output edition, ID, target month, issue, last observation month and value L, actual Y, prediction F and latest training target. Include commit, configuration and export hashes. Require all 54 distinct monthly keys, identical issues, actuals and persistence values. Do not silently intersect. Record residual Y−F, MAE = mean absolute residual, RMSE = square root of mean squared residual, direction = 100 × fraction with sign(Y−L) equal to sign(F−L), including exact ties only against ties. Persistence gain = 100 × (1−MAE/model E01 MAE), using unrounded errors. Report high vs lower volatility using trailing six-month PPI sample SD above vs at/below the initial training median.

For paired differences resample the monthly absolute loss differences in circular blocks of six with uniform starting positions, 2,000 replications and 2.5/97.5 percentile limits. Treat as exploratory. For the selected model alone use symmetric bands with radius at one-based rank ceil(0.8 × (n+1)) of sorted validation absolute errors. Report inclusive coverage and mean width. Calibration reuses selection data. No coverage guarantee. Reserve fresh outcomes for confirmatory work.
