# Experiment ledger
Protocol 1, snapshot 20261216, seed 42. See [protocol](EXPERIMENT_PROTOCOL.md) for dates and refits, [trials](reports/validation_trials.csv) for the grid with seconds, [lock](selection.json) for exact features and parameters and [performance](reports/performance.md) for all holdout scores. Local artifacts/metrics.csv contains evaluation runtimes. No model was promoted on holdout results.

|Family|History|With external indicators|Holdout MAE, history → augmented|
|---|---|---|---|
|OLS|E03|E04|11.360 → 10.633|
|Ridge α 100|E05|E06|11.416 → 9.665|
|Random Forest depth 3 → 6|E07|E08|12.332 → 10.703|
|XGBoost depth 2|E09|E10|12.108 → 11.823|

All learned configurations selected change targets. E01 persistence scored 12.479 and E02 seasonal 28.705. Persistence predicts unchanged, so its zero direction score means no exact ties. E08 won validation narrowly over E10 and cut test MAE 14.23% vs E01. E06 had the lowest primary test MAE. The E08 versus E01 paired difference of −1.776 has exploratory bounds −4.244 to +0.480. Its residual lag-one correlation of 0.375 indicates runs of errors. In the 15 higher-volatility months E08 MAE was 11.102 vs 15.929 for persistence. In 39 quieter months it was 10.550 vs 11.152.

All four augmented pipelines had lower mean errors. Evidence is suggestive, particularly for Ridge. Most paired ranges include zero. The forest comparison includes a depth change and cannot isolate the contribution of inputs. Separate fixed Ridge ablations A01 through A05 remove Brent, WTI, FX, gas and GPR respectively. MAE rose 0.401, 0.210 and 0.241 on removing Brent, WTI and GPR respectively. It fell 0.042 without FX and 0.367 without gas. These estimates depend on correlated features. S01 delaying the external inputs one month raised MAE 1.852 to 11.516, erasing the apparent advantage over E05. Freshness matters in this sample.

The early January 2027 preview is 319.788 points as of Dec 16 vs November 342.305. The two one-month oil changes account for about −20 points together in that fitted forest. See [explanations](reports/explainability.md). This is model behavior. No causal, trading or procurement inference follows.
