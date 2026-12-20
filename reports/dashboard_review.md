# Dashboard review • December 16, 2026

The local Streamlit app ran on localhost port 8517 in Chrome 159.0.8154.60 with Playwright 1.66.0. The six desktop screenshots use 1450 px width and heights extended to capture the content. Mobile screenshots use a 390 × 844 viewport. These are new browser captures. The audit preserved the original docs/screenshots directory. The v1.0.0 release smoke test subsequently refreshed those separate captures.

|Section and current dashboard.py lines|Desktop and mobile evidence|Observed checks|
|---|---|---|
|Market overview 134–202|[Desktop](dashboard_screenshots/overview.png) · [Mobile](dashboard_screenshots/mobile-overview.png)|November PPI 342.305, +0.29% monthly. November Brent 95.66, WTI 89.38, INR/USD 93.63, gas 3.03, GPR 119.04. Switching to 1Y produced 12 points. Hover returned December 2025 PPI 282.211.|
|Historical analysis 205–263|[Desktop](dashboard_screenshots/history.png) · [Mobile](dashboard_screenshots/mobile-history.png) · [Detail](dashboard_screenshots/mobile-history-detail.png)|Trend, pairwise correlation heatmap and lag chart rendered. Switched to WTI percentage changes and advanced lead from two to three. Missing months remain gaps.|
|Forecasting 266–334|[Desktop](dashboard_screenshots/forecast.png) · [Mobile](dashboard_screenshots/mobile-forecast.png) · [Detail](dashboard_screenshots/mobile-forecast-detail.png)|E08 319.788, prior print 342.305. December remains a gap. GPR reference October, other inputs November. Month-end errors and empirical coverage are separate from the experimental preview.|
|Model performance 337–383|[Desktop](dashboard_screenshots/performance.png) · [Mobile](dashboard_screenshots/mobile-performance.png) · [Detail](dashboard_screenshots/mobile-performance-detail.png)|E08 MAE 10.703, RMSE 13.822, 66.7% direction. E10 selection displayed RMSE 14.829. Residuals use actual less forecast.|
|Explainable AI 385–454|[Desktop](dashboard_screenshots/shap.png) · [Mobile](dashboard_screenshots/mobile-shap.png) · [Detail](dashboard_screenshots/mobile-shap-detail.png)|Top ten bars per plot by absolute magnitude. Global training importance and signed local contributions have different meanings. Switched E08 to E06 and E10 and verified 333.356 and 323.509. All contributions are in the expandable table. No causal interpretation.|
|Data and methodology 455–475|[Desktop](dashboard_screenshots/sources.png) · [Mobile](dashboard_screenshots/mobile-sources.png)|Expanded retrieval dates, forecast protocol and known limitations. All 21 distinct source URLs were present. See link checks below.|

## Data path and usability

The app reads saved CSV and Parquet tables, source metadata and the selection lock. See app.py lines 1–10 and src/chempredict/dashboard.py lines 478–543. No model loading, training or data collection runs in the view. The dashboard identifies WPU0614 as monthly US PPI, basic organic chemicals, 1982 = 100, unadjusted. It makes no purchase-price or savings claims. Raw prints through December 8 for energy and December 11 for FX appear only in source freshness. File modification, first publication and vintage are separate concepts. The November PPI update is dated December 15. See [FRED](https://fred.stlouisfed.org/series/WPU0614).

The three Chrome downloads were parsed and compared with local pipeline files using pandas at 1e−12 numeric tolerances. Backtest has 864 rows and metrics 16. Forecast has one E08 row with issue, month, last, prediction and experimental status. Files and browser log are local under artifacts/acceptance. Tests in tests/test_dashboard.py lines 12–34 cover navigation and incomplete states.

No page errors or main-column horizontal overflow appeared. Cards stack cleanly and plot labels remain legible at the tested width. Wide grids require internal scrolling and the mobile source register wraps densely. No physical phone, screen reader or other browser engine was tested.

## Findings and disposition

|Severity|Evidence and implication|Action and status|
|---|---|---|
|Medium|At 41c088c dashboard.py lines 465–479 checked only shap.csv. An isolated partial directory reproduced FileNotFoundError on metrics.csv.|Fixed missing and zero-byte core output handling, lines 478–505. Empty and partial fixtures now display a recovery message. Nonempty malformed files still require pipeline validation.|
|Medium|At 41c088c lines 178–193 and 319, historical scores shared the preview card and the CSV dropped the ID. Early accuracy could be inferred incorrectly.|Fixed the card, forecast copy and export, lines 178–195, 266–334. Keep the early estimate outside month-end performance claims.|
|Low|The first revised input table clipped its date on narrow screens. The full metrics grid and source text remain dense, lines 300–313, 370–383 and 455–475.|Moved the common bound to a caption and rechecked mobile. Use the metrics download for wider analysis.|
|Low|Direct HTTP checks returned 200 after redirects for 17 of 21 destinations and 403 for four BLS requests. See DATA_SOURCES.md lines 6, 15 and artifacts/acceptance/links.log.|Verified the [FAQ](https://www.bls.gov/ppi/faqs/questions-and-answers.htm), [calendar](https://www.bls.gov/schedule/news_release/ppi.htm), [delay notice](https://www.bls.gov/bls/2025-lapse-revised-release-dates.htm) and [archived release](https://www.bls.gov/news.release/archives/ppi_01142026.htm) through a separate web reader. Keep the official links. Automated access remains environment-dependent.|
