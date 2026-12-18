# Independent comparison contract
Only share the protocol, data-source definitions and checksums, dates and metric definitions. Keep source code, predictions and test summaries private until the other implementation has frozen its own configurations. Record whether its developer saw any scores before locking. Treat any exposed holdout as descriptive.

1. Match the six series, snapshot hashes, monthly thresholds, delayed PPI vintages, GPR proxy/buffer and date boundaries in EXPERIMENT_PROTOCOL.md. Check E01 and E02 first. If a panel or timing rule differs, report separate studies.
2. Independently export one row per target with edition, experiment, issue date, observation month, latest known PPI, actual, prediction and last available training month. Use original index points. Record commit, config, seed and SHA-256 of each export.
3. Once both sets are locked, require identical 54 unique monthly keys, identical actuals and carry-forward baselines. Never silently intersect dates. Report MAE, RMSE, direction and persistence gain, then paired block differences. Compare validation-selected methods and equal-feature families separately. Do not optimize a new configuration on these outcomes.

No Learning Edition files, results or claims are included here.
