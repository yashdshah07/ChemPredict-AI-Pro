# Technical interview guide
**What was the hypothesis?** Test whether public indicators reduce absolute next-month benchmark errors beyond history alone. Results favor augmentation in the sample but sensitivity and serial dependence weaken generalization.

**Why this series?** WPU0614 is a long monthly US selling-price index. The question concerns broad upstream exposure. An Indian invoice would require product, geography and contract-specific data.

**Where is the time gap?** At December 2025 month end the newest PPI was September. Walk through the January 2026 forecast in availability.parquet and the corresponding ALFRED column. A naive one-row lag would have leaked December.

**How were revisions handled?** Historical vintage columns for inputs and refit labels, later revised outcomes for scoring. GPR development reconstruction is a source of hindsight. A new study could wait for a longer all-vintage validation period.

**Why changes and lags?** Persistent levels can induce misleading correlations. Predicting departure from the last print gives a natural anchor. Fractions normalize scales. The six-month SD is backward-looking. Daily means omit blanks and require 15 observations.

**What does the baseline know?** Persistence has no directional movement. Its exact three-class hit rate here is zero. The seasonal comparator tests prior-year repetition. Both are essential even if a learned method wins.

**How did tuning work?** Use identical validation months and fold-only transforms. Compare level/change targets, two penalties or depths, then lock minimum MAE. Monthly expanding refits admit past outcomes only after release. E08 won validation. E06 led the ten primary methods on test.

**How are errors interpreted?** MAE is average miss in points. RMSE penalizes large misses. Signed errors reveal bias. Compare differences paired by month and resample contiguous blocks to retain local dependence. A zero-crossing range discourages a strong claim.

**What did SHAP explain?** For the preview forest, add the last print and expected change to get the reference. Add signed feature attributions to recover the forecast. Features sharing information can redistribute importance. This decomposition cannot attribute economic causes.

**Why no guaranteed range?** A validation absolute-error quantile achieved 75.9% test coverage against 80% nominal. Calibration and selection overlap, errors cluster, and the preview has different timing.

**What would you demonstrate?** Trace one source hash through a vintage matrix and a feature row. Run make test and inspect the lock. Open the residual view, download the predictions and reproduce MAE. Explain which parts the agent implemented and identify your own verified work.
