# Independent final acceptance audit

**CONDITIONALLY APPROVED** for a local, retrospective research demonstration. Audited December 16, 2026 at `41c088ce67b3ed27e67ecd8f8d69de3b3105123f` on main. The initial tree was clean. The numerical study reproduces. Keep E08 as the selected model, describe reconstructed development data explicitly, and distinguish the experimental early preview from month-end evaluations. Public availability of every historical input cannot be proved. No invalidating test-label leak was found. No replacement study, new holdout, protocol amendment, target change or post-test tuning was performed.

[Acceptance checklist](acceptance_checklist.md) · [Browser evidence](dashboard_review.md) · [Portfolio wording](resume_claims_verified.md) · [Comparison package](../comparison_package/README.md)

## What the forecast rows establish

Recomputed from artifact predictions, joined to raw December 16 WPU0614 truth. For every ID, the keys are exactly January 2022–June 2026, one issue on each preceding calendar month-end from December 31, 2021 through May 31, 2026. All 864 rows agree on common truth and last eligible print by month. No dropped dates or intersections. Residual = actual minus forecast. MAE averages absolute residuals, RMSE takes the square root of mean squared residuals. Hits require matching three-way signs relative to the last print. No actual ties, so persistence has zero hits. Gains compare unrounded MAE with E01. Values below are index points except counts and percentages.

| ID   |   n |      MAE |     RMSE |   hits |     dir% |      gain% |
|:-----|----:|---------:|---------:|-------:|---------:|-----------:|
| E01  |  54 | 12.47919 | 16.27102 |      0 |  0.00000 |    0.00000 |
| E02  |  54 | 28.70500 | 37.26548 |     27 | 50.00000 | -130.02303 |
| E03  |  54 | 11.36006 | 14.80952 |     33 | 61.11111 |    8.96793 |
| E04  |  54 | 10.63309 | 13.34365 |     39 | 72.22222 |   14.79337 |
| E05  |  54 | 11.41635 | 14.91586 |     32 | 59.25926 |    8.51684 |
| E06  |  54 |  9.66456 | 12.43173 |     40 | 74.07407 |   22.55457 |
| E07  |  54 | 12.33183 | 16.42464 |     29 | 53.70370 |    1.18079 |
| E08  |  54 | 10.70340 | 13.82181 |     36 | 66.66667 |   14.22994 |
| E09  |  54 | 12.10800 | 16.05404 |     32 | 59.25926 |    2.97441 |
| E10  |  54 | 11.82289 | 14.82880 |     37 | 68.51852 |    5.25915 |
| A01  |  54 | 10.06533 | 12.97068 |     41 | 75.92593 |   19.34309 |
| A02  |  54 |  9.87499 | 12.78494 |     40 | 74.07407 |   20.86827 |
| A03  |  54 |  9.62206 | 12.45472 |     41 | 75.92593 |   22.89513 |
| A04  |  54 |  9.29799 | 11.97661 |     37 | 68.51852 |   25.49200 |
| A05  |  54 |  9.90598 | 12.72712 |     40 | 74.07407 |   20.62000 |
| S01  |  54 | 11.51613 | 15.22100 |     32 | 59.25926 |    7.71730 |

**Two corrections to the request.** E10 has squared-error sum 11,874.243849439164. Dividing by 54 and taking the square root gives **14.828803**, rounded **14.829**. The supplied 14.173 is unsupported. The pasted number itself carries no visible star. No matching footnote or alternative formula was found in the versioned record, Git text search, score log or performance table. Its asterisk has no verifiable meaning. E06 gain is **22.554567%**, which rounds directly to **22.55%**. Rounding first to the displayed 22.555% and then to two decimals could explain 22.56%. Use full precision. See artifacts/metrics.csv lines 7, 9, 11, reports/performance.md lines 17–21 and tests/test_acceptance.py lines 203–272.

E06 Ridge leads E01–10. Across **all 16**, the gas-omission Ridge diagnostic A04 has the smallest MAE, 9.298. Neither changes selection. The validation-selected E08 reduced historical MAE by 14.23% versus persistence. Its paired difference E08 minus E01 is −1.776 points with exploratory 95% bounds [−4.244, 0.480]. Residual lag-one correlation is 0.375. Its 15 higher-volatility months and 39 lower-volatility months yielded MAEs of 11.102 and 10.550. These are small descriptive subgroups.

## Selection and isolation

All times on December 16, 2026 in IST. Git author and committer times agree. These are local records of retrospective development, separate from simulated historical issue dates.

|Evidence|Finding|
|---|---|
|6abdf23 at 14:03:57, c5fa0bd at 14:08:12|Protocol, splits, grid and dependency lock preceded scoring. Input hashes, selection algorithm and walk-forward code were in place by c5fa0bd. See EXPERIMENT_PROTOCOL.md lines 2–12 and experiment.yaml lines 1–19.|
|artifacts/validation.csv and artifacts/selection.json at 14:08:32|30 candidates, 69 common validation targets each, 690 retained rows for ten winning specifications. The clean trial table matches reports/validation_trials.csv lines 2–31 excluding runtime. Validation uses the November 30, 2021 vintage. E08 9.488437 beats E10 9.513706 by only 0.025269.|
|3ae5dec at 14:08:45|Committed selection.json lines 1–357, validation trials and evidence before recorded holdout output. E08 and the radius are locked. score.log began in the same second, backtest.csv created at 14:08:51. ef2e92a at 14:09:58 records the results.|
|fc47322 and 41c088c|Later changes included acquisition, source display and a known-publication guard. No diff from 3ae5dec in models.py, evaluation.py, design files, selected specs or trials. The guard rejects an unavailable input without changing any selected values.|

The evidence supports genuine preselection under this protocol. The development function restricts eligible features and vintage columns before walking the grid. It minimizes validation MAE, with ordered ties. No recorded test-driven changes to features, grid, winner, missing-value handling, splits or protocol. The full snapshot and data-quality summaries existed before selection. Git and filesystem times cannot exclude unlogged runs or prior human knowledge of outcomes. A same-second log cannot prove subsecond order. Use fresh outcomes for confirmation. The fingerprint covers five design files, not every code or artifact byte. Preserve the Git checkpoint alongside it.

The learned models all won with a change target. E03/04 use OLS, E05/06 Ridge α=100, E07/08 64-tree forests with minimum leaf 4 and depths 3/6, E09/10 histogram boosting with 60 trees, learning rate 0.05 and depth 2. Odd IDs use nine historical inputs, even IDs add ten external inputs. E01 carries the last print and E02 uses the target month one year earlier. The five omissions and S01 inherit E06. See src/chempredict/models.py lines 15–78, evaluation.py lines 79–185, selection.json lines 11–356 and tests/test_acceptance.py lines 275–299.

## Information available at each issue

Verified the 67 raw file hashes against both manifests, parsed dates and recalculated all monthly vintage matrices from CSV and Stata. Audited 225 targets × six input series, 132 label vintages, both feature sets and every retained validation/test train count and cutoff. The detailed ledger is data/processed/availability.parquet. Month is the target, observation is the latest reference month, vintage identifies the source version, publication records a known release or dissemination date and available_by is an access bound. The ledger covers latest endpoints. Earlier values come from the same column. The new availability_assumed field separates assumptions from dated observations.

|Sources|Target months and counts per series|Evidence and limitation|
|---|---|---|
|PPI and four daily feeds|May 2008–January 2016, 93 each|April 2008–December 2015 issues use January 31, 2016 ALFRED history, observation caps retained. The modeled bound is the end of the following month. No contemporaneous row-level release proof.|
|Same five feeds|February 2016–December 2026, 131 each|One matching month-end ALFRED column per issue through November 2026. This verifies archived availability by the issue date, subject to source accuracy. It does not establish exact first-release times.|
|Same five feeds|January 2027 only|December 16 current files, through November. Original timestamps and hashes in retrieval.json lines 2–36.|
|GPR|May 2008–November 2021, 163|Uses October 2021 version, internally saved November 18, 2021. All 69 validation origins are reconstructed. Observation cutoff is two months before issue month, with assumed access by the end of the second month after observation.|
|GPR|December 2021–January 2027, 62|61 eligible archive versions October 2021–November 2026. Use the most recent filename through the prior month-end. Missing February 2022 makes the January version serve two issues. All 54 holdout issues use archived versions. Public access by issue remains assumed.|

**Revision exposure is real.** Four of 96 January 2008–December 2015 PPI levels differ between the January 2016 and latest columns, by up to 4.8 points. Nine of 165 January 2008–September 2021 GPR levels differ between the first archive and latest, by up to 10.1651. These comparisons establish revision potential, without measuring the unknown error relative to the original releases. [The GPR authors](https://www.matteoiacoviello.com/gpr.htm) document a 2021 search-method change. All training windows inherit earlier proxy histories. Reconstructed GPR could bias validation, selection and interval calibration. Both proxy sources predate the first test issue. This supports a retrospective comparison with approximate development histories.

**Archive timing correction.** At 41c088c, features.py lines 14–26 assigned the archive month-end as availability. Comparing Stata headers to the saved ledger found four nonproxy rows with earlier claimed bounds. October 2021 was saved November 18 for the November 30 issue. January 2022 was saved February 16 for February 28 and March 31 issues. July 2023 was saved August 1 for August 31. The extra month insulated all four issues. Save times are evidence of file creation only. The metadata now uses the buffered issue as the assumed access bound for all 62 archived GPR rows. It retains filename vintage and leaves publication null. Verified exact equality of both feature matrices and labels with the baseline. See src/chempredict/features.py lines 12–46, preprocess.py lines 165–203 and tests/test_acceptance.py lines 34–121.

**Refit and release checks.** Training begins with May 2008 targets. At each issue only nonmissing labels from its PPI column enter. Training ends November 2021 for the first test (163 rows) and April 2026 for the last (216). The unscored November–December 2021 gap allows publication. Past holdout outcomes enter later fits only after release. At October, November and December 2025 month ends the latest observations were August, September and September respectively. The January 2026 forecast trained through September 2025, 209 labels. See [BLS delays](https://www.bls.gov/bls/2025-lapse-revised-release-dates.htm), [November release](https://www.bls.gov/news.release/archives/ppi_01142026.htm) and data/interim/release_bounds.csv. Only three availability rows have a populated publication field, two for September 2025 and one for November 2026. The guard checks the latest input only. Label timing relies on ALFRED. The partition rejects issue-month or later labels. Evaluation truth enters after prediction. See features.py lines 77–103 and evaluation.py lines 26–64, 90–107, 158–187.

The code restricts observations before forming 13-month windows. Latest and prior PPI, trailing six-month mean and sample SD, one- and three-month changes, prior-year seasonal level and calendar terms all align. Daily months require 15 nonmissing days, with sparse change endpoints left missing. S01 moves the external observation cap back one more month while retaining the same vintage rule. Five sparse latest-history WTI months do not create missing features in either actual matrix. Fold-local median imputation and linear scaling are fitted exclusively on training rows. No future fill was found. See preprocess.py lines 58–104, features.py lines 50–74, models.py lines 59–78 and tests/test_models.py lines 21–26.

**Perturbation tests.** For January and April 2022, January 2026 and January 2027, replacing future columns and out-of-window observations with extreme values left both feature variants unchanged. Altering future features and later label vintages left E06/E08/E10 forecasts unchanged. As positive controls, changing October 2018 in the later GPR proxy changed a January 2019 feature and changing November 2012 in the 2016 PPI proxy changed the January 2013 level and rolling mean. See tests/test_acceptance.py lines 123–200 and 302–312. These probes establish specific protections and limitations, without demonstrating complete real-time fidelity.

## External indicators and uncertainty

Here a positive difference is history MAE less augmented MAE, the opposite sign to reports/performance.md lines 31–34. Percentages divide by the history model's MAE. Each pair shares the exact same 54 issues and actuals. Intervals are in index points.

|Family|History|Augmented|Difference|Improvement|Dates|Frozen 95% limits|Audit 95% limits|Audit familywise limits|
|---|---:|---:|---:|---:|---:|---|---|---|
|OLS E03/04|11.360|10.633|0.727|6.40%|54|[−1.289, 2.630]|[−1.364, 2.698]|[−1.966, 3.159]|
|Ridge E05/06|11.416|9.665|1.752|15.34%|54|[0.029, 3.663]|[−0.059, 3.592]|[−0.525, 4.083]|
|Forest E07/08|12.332|10.703|1.628|13.21%|54|[−0.050, 3.411]|[−0.067, 3.400]|[−0.497, 3.903]|
|XGBoost E09/10|12.108|11.823|0.285|2.35%|54|[−1.309, 1.834]|[−1.340, 1.831]|[−1.799, 2.224]|

All four sample MAEs fell. Only Ridge excludes zero in the frozen individual comparison. That result is fragile. The forest comparison also changes depth from 3 to 6, preventing a clean attribution to added predictors.

The independent check reconstructed all 11 paired differences and their original 2,000-draw limits. For each draw, resample contiguous six-month blocks of monthly paired absolute-loss differences with replacement and circular wrap, concatenate to 54 and take the mean. Use seed 42 and percentile limits. This preserves pairing and local dependence. Six months gives just nine block lengths. The additional audit columns use 50,000 draws of the same saved losses, first at 2.5/97.5 percentiles and then 0.625/99.375 for approximate 95% familywise coverage across four comparisons by Bonferroni. No estimator or frozen statistic was changed. See src/chempredict/report.py lines 10–43, tests/audit_diagnostics.py lines 35–72 and artifacts/acceptance/diagnostics.log.

At 50,000 draws Ridge's lower individual limit varies from +0.024 at length three to −0.059 at six and +0.023 at twelve. All four adjusted intervals include zero at each length. With overlapping forecasts, possible regime changes, few independent blocks and uncertainty in the historical information set, these approximations cannot establish repeatable improvement for any family. The protocol's descriptive result stands.

|Fixed Ridge diagnostic|MAE|Diagnostic minus E06|Frozen paired 95% limits|
|---|---:|---:|---|
|A01 omit Brent|10.065|+0.401|[0.010, 0.931]|
|A02 omit WTI|9.875|+0.210|[0.013, 0.447]|
|A03 omit FX|9.622|−0.042|[−0.574, 0.449]|
|A04 omit gas|9.298|−0.367|[−1.360, 0.629]|
|A05 omit GPR|9.906|+0.241|[−0.110, 0.662]|
|S01 extra observation lag|11.516|+1.852|[0.401, 3.568]|

The first two individual omission intervals narrowly exclude zero. These are exploratory, correlated comparisons. The lagged Ridge lost its edge over E05 by 0.100 points. This check changes observation freshness for Ridge. It provides no estimate of economic impact or performance under a different publication process.

## Validation error band

E08 used 69 expanding predictions for February 2016–October 2021 against the November 30, 2021 PPI vintage. The 56th sorted absolute error, ceil(0.8 × 70), was 14.160882620647328. The committed radius predates test scoring. Every endpoint equals forecast ± that radius. The 54 intervals covered 41 actuals inclusively, **75.9259%**, and mean width was **28.321765** points. No test calibration found. Model selection reused the calibration observations. Serial dependence, changing volatility and a small sample preclude guaranteed future coverage. No interval is validated for mid-month issues. See evaluation.py lines 125–147 and 170–175, selection.json line 356, tests/test_acceptance.py lines 266–272.

## January 2027 experimental early preview

Confirmed E08 **319.788089** on December 16, 2026 against **342.305** for November, a model difference of −22.516911 index points. [BLS via FRED](https://fred.stlouisfed.org/series/WPU0614) independently confirms the December 15 update and measurement, a monthly unadjusted US basic organic chemicals producer price index, 1982 = 100. It is a US domestic producer selling-price measure. It cannot be converted to an Indian invoice. The issue is the recorded snapshot date, with no evidence of external publication. January is the next calendar target, two observations beyond November. Historical forecasts were issued at month-end. The preview was 15 calendar days early and could change with subsequent releases or revisions. It has no measured early-issue accuracy.

|Input|Exact observation basis for the preview, rounded here|Availability evidence|
|---|---|---|
|WPU0614|Jan 276.839 for seasonality. Jun–Nov 2026 in order 338.752, 321.569, 324.193, 327.947, 341.324, 342.305|December 16 file retrieved 08:27:44 UTC. November disseminated December 15. Earlier values are the versions in this file.|
|Brent USD/bbl|Aug, Oct, Nov means 91.076, 123.9272727273, 95.6623809524 over 20, 22, 21 days|December 16 at 08:27:53 UTC|
|WTI USD/bbl|83.8976190476, 102.0663636364, 89.3795 over 21, 22, 20 days in the same months|December 16 at 08:28:02 UTC|
|INR per USD|95.4442857143, 95.5166666667, 93.63 over 21, 21, 19 days|December 16 at 08:28:12 UTC|
|Henry Hub USD/MMBtu|2.7852380952, 2.9877272727, 3.028 over 21, 22, 20 days|December 16 at 08:28:21 UTC|
|GPR|Jul 168.6860504150, Sep 155.9397583008, Oct 150.5200042725|November archive saved November 30 at 09:46, time zone unspecified. Access assumed by December 16. Exact public release unknown.|

Daily inputs use every nonmissing day of the specified months. The exact observations are in data/raw/20261216 and the November Stata member of data/raw/vintages/GPR-2026.tar.xz. The 19 ordered input values are in artifacts/shap.csv lines 2–20. PPI mean 332.681667, sample SD 9.188181, calendar sine 0.5 and cosine 0.8660254. The last, prior, seasonal and changes derive from the listed levels. Neither partial December daily values nor November GPR enters the preview. The last eligible training label is November, 223 rows. See retrieval.json lines 2–43, preprocess.py lines 95–104, features.py lines 50–93 and artifacts/preview.csv lines 1–4.

## Explanations and artifacts

Reloaded local E06, E08 and E10 joblib pipelines. Matched all 19 ordered names and inputs per model to the SHAP output and verified fresh-model agreement over training and preview rows. Compared local vectors and training mean absolute contributions using the linear coefficient identity on all transformed training rows for Ridge, tree-path TreeExplainer for the forest, and native prediction contributions for XGBoost. The forest check shares the SHAP library with production. Global values describe the final fit on training data. Individual explanations refer only to the preview. Change-model bases include the fixed latest PPI plus expected change.

|Fit|Base|Sum of signed contributions|Preview|Maximum absolute reconstruction error across 224 rows|
|---|---:|---:|---:|---:|
|E06|342.977726|−9.621717|333.356009|7.11 × 10⁻¹⁵|
|E08|342.935511|−23.147422|319.788089|2.13 × 10⁻¹⁴|
|E10|343.002952|−19.493740|323.509210|9.54 × 10⁻⁶|

All pass 0.001 points. For E08, the top global values are one-month Brent 4.702 and WTI 3.669. Their local contributions sum to −20.016 points. Correlated features can share attribution. SHAP gives no causal evidence. See src/chempredict/explain.py lines 14–92, tests/audit_diagnostics.py lines 79–122 and reports/explainability.md lines 30–55.

## Reproduction and software checks

Used the local bootstrap uv 0.13.16, locked Python 3.12.16 and the repository's two-thread limits on Darwin arm64. A Git archive under ignored artifacts/acceptance/clean started with only the raw cache added, no virtual environment, derived tables, fitted objects or prior predictions. uv lock --check resolved the project and uv pip check found 84 compatible installed packages. Dependency sync reused the package cache. The lock constrains Python to 3.12.x. Runtime and memory are local observations, not performance promises.

|Run under artifacts/acceptance|Seconds wall|Max RSS bytes|Outcome|
|---|---:|---:|---|
|baseline.log, original restore + all + test + verify|55.80|463,650,816|Ruff 20 files, original 33 passed, all seven hashes matched|
|cached.log, repeat all + test + verify|32.26|456,343,552|33 passed, all seven matched|
|network.log, first independent recovery|29.00|115,572,736|Stopped at wrong WTI vintage. Preserved the failed response.|
|retry.log, clean network restore + validate|486.96|311,738,368|Recovered all 67 from remote sources, including 55 vintage batches. Exact hashes and recovery URLs checked independently.|
|updated.log, separate updated clean environment|55.11|457,883,648|40 passed before final two additional checks, all seven matched|
|network-final.log, final pipeline on remotely recovered inputs|35.42|455,426,048|Ruff 22 files, 42 passed, all seven matched|
|final.log, main workspace test + verify|—|—|42 passed, zero skips or failures, all seven matched|

The seven files are selection.json, validation.csv, backtest.csv, preview.csv, pairs.csv, regimes.csv and shap.csv under artifacts. Each regenerated digest matches reports/replay.sha256 lines 1–7. Variable training times and binary model files have no byte identity claim. The original tests meaningfully reject malformed dates, delayed releases, unreleased labels and non-training preprocessing statistics. Some evidence was circular or limited. tests/test_artifacts.py lines 16–50 used production metrics, replayed only two E08 months and checked width without calibration rank. tests/test_integration.py lines 28–51 compared only included labels and substituted a spy for the walk. The original browser test checked file size. Added tests verify the complete eligible label set, raw vintage matrices, order and omission groups, dates, independent losses, direction, calibration and perturbations. The manual diagnostic checks attributions and block limits. Downloads were compared separately. Tests still depend on the locked stack and local raw files.

### Commands and evidence

The following commands were executed from the project or the indicated isolated directories. Logs in artifacts/acceptance are local and excluded from Git. The comparison package contains public metadata and instructions only. No access to the other edition, Git push or publication.

```sh
git status --short --branch
git rev-parse HEAD
git log --format='%h %ai %ci %s'
git log --all -S'14.173' --oneline
git diff c5fa0bd HEAD -- src/chempredict/{features,evaluation,models,preprocess}.py
.bootstrap/bin/uv lock --check
# Original isolated baseline
mkdir -p artifacts/acceptance/clean/data
git archive 41c088c | tar -xf - -C artifacts/acceptance/clean
cp -R data/raw artifacts/acceptance/clean/data/
export PATH="$PWD/.bootstrap/bin:$PATH"
(
  cd artifacts/acceptance/clean
  make setup
  uv pip check
  .venv/bin/python -V
  /usr/bin/time -l make restore all test verify
  /usr/bin/time -l make all test verify
)
# In separate network and retry directories with the clean environment linked
# First attempt from the unmodified Git archive
/usr/bin/time -l make restore validate
# Retry in a fresh directory with configuration and manifests copied from clean
/usr/bin/time -l make -f ../clean/Makefile restore validate
# In retry after adding current source, tests, documentation and build files
export PYTHONPATH="$PWD/src"
/usr/bin/time -l make all test verify
# In the project root in separate shells
make features test verify
export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 VECLIB_MAXIMUM_THREADS=2 MKL_NUM_THREADS=2 NUMEXPR_NUM_THREADS=2
.venv/bin/python tests/audit_diagnostics.py
STREAMLIT_SERVER_PORT=8517 make dashboard
curl -sS localhost:8517/_stcore/health
sh artifacts/acceptance/browser.sh
# From the isolated smoke directory using a copy with port 8517
uv run --no-project --python 3.12 --with playwright==1.66.0 python tests/browser_smoke.py
# Project root
make test verify
git diff --check
git status -sb
```

## Findings and acceptance conditions

Line numbers refer to src/chempredict unless another location is specified. No Critical finding. See [dashboard findings](dashboard_review.md) for the visual and export issues.

|Severity|Evidence|Implication|Recommended correction and verification status|
|---|---|---|---|
|High|EXPERIMENT_PROTOCOL.md lines 5–8, features.py lines 12–46, tests/test_acceptance.py lines 191–200 and 302–312|Proxy revisions can influence validation and calibration. First public access remains unknown for GPR.|Verified exposure, unresolved historically. Restrict claims to this simulated study. Require observed vintages and fresh outcomes for stronger claims.|
|Medium|41c088c features.py lines 23–26, archived Stata headers and original.parquet under artifacts/acceptance|Four ledger entries predated file creation. A filename could be mistaken for access evidence.|Corrected metadata and tested against header dates. The 62 assumed GPR bounds now use the issue. Preserve the assumption label.|
|Medium|reports/performance.md lines 17, 21, artifacts/metrics.csv lines 7, 11|The supplied XGBoost number and Ridge rounding misstate results.|Verified corrected values above. Use 14.829 and 22.55%. Star provenance unresolved.|
|Medium|reports/performance.md lines 30–44, selection.json lines 105–150, tests/audit_diagnostics.py lines 35–72|Individual limits are unstable, depth changes confound forest attribution and calibration reuses validation.|Verified. Retain sample language and exploratory intervals. Avoid guaranteed coverage and superiority claims.|
|Medium|restore.py lines 17–58 and 82–89, network.log|The first WTI response said 20261215 for a 20261216 request. The response cache retains the rejected file, so rerunning there can repeat the failure.|Verified fail-closed behavior. A fresh isolated retry matched all hashes. Keep failed bytes separate and retry in an empty destination. Never relabel a conflicting vintage.|
|Medium|41c088c dashboard.py lines 178–193, 319, 465–479|Incomplete tables crashed the app and early-issue exports lacked model ID and context.|Corrected, verified by two new missing-state tests and three real exports.|
|Low|evaluation.py lines 79–87, 151–155, Git 3ae5dec and score.log timestamps|The lock cannot prove unrecorded behavior or protect standalone stages against every altered processed file.|Use the frozen commit and full validation sequence. Preselection is supported within the available record.|
|Low|dashboard.py lines 300–313, 370–382, 456–474, DATA_SOURCES.md lines 6–15|Dense tables on narrow screens and automated BLS 403 responses limit usability.|Access date moved into a caption. Official pages independently opened. See dashboard_review.md for remaining limits.|

Approval covers this frozen research comparison, transparent AI-assisted portfolio presentation and local dashboard. The conditions are ongoing reporting limits. Keep the selection fixed, qualify revision risk, present the early forecast separately, and avoid commercial, causal or future-performance claims.

## Owner acceptance and release freeze · v1.0.0

All five development milestones and the independent technical audit are complete. The project owner personally approved the dashboard design, layout, visual identity and user experience, reviewed and accepted the scientific limitations, and authorized the local release. The project is accepted as an AI-assisted retrospective ML research application for portfolio use. The independent scientific assessment remains **CONDITIONALLY APPROVED**. Full point-in-time certification is outside this acceptance. No further development is required for v1.0.0. Future changes require separate version authorization. See [release notes](../RELEASE_NOTES.md).
