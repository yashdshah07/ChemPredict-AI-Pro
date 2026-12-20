# Portfolio evidence review

The original [claims](resume_claims.md) describe project outputs. The implementation and runs were AI-assisted. The audit verified artifacts and behavior. It cannot certify who understands or independently built each component.

|Proposed claim and original lines|Classification|Evidence and wording boundary|
|---|---|---|
|Research scope and AI assistance, 2, 6, 10|Verified|PROJECT.md lines 1–5 and README.md lines 1–6 describe the US benchmark and assisted implementation. Disclose assistance.|
|54 expanding-window monthly tests, 6, 11|Verified|864 matched rows, 16 specifications. tests/test_acceptance.py lines 202–271.|
|Validation-selected Random Forest, 6, 12|Verified|3ae5dec, selection.json lines 9, 123–150 and all 30 trials. Historical selection uses reconstructed development data.|
|14.23% lower MAE than persistence, 6, 13|Supported with qualification|Sample comparison only. Paired difference −1.776 points, exploratory 95% interval [−4.244, 0.480]. reports/performance.md lines 12, 19, 30.|
|Results sensitive to delay, 6, 14|Supported with qualification|S01 tests augmented Ridge only. Additional lag increased MAE by 1.852 points here. reports/performance.md lines 17, 22, 40.|
|Dashboard and SHAP, 15|Verified|Six working views and three preview decompositions. See dashboard_review.md and tests/audit_diagnostics.py lines 80–122. SHAP describes fitted associations.|
|Personally designed, coded, debugged or understood each step, 2, 10–15|Requires independent user demonstration|Trace a delayed release into a refit, recompute the paired loss, reproduce one attribution and explain personal contributions without assistance.|
|Sole authorship, preselected Ridge, proven future gains, live deployment, business use, procurement savings, trading returns or Indian purchase prices, 17|Unsupported|No evidence supports these assertions. E06 led the ten primary test results after selection. The benchmark is a US index.|

## Three project bullets

- AI-assisted forecasting study compared 16 specifications across 54 monthly US basic organic chemicals PPI targets using expanding-window refits.
- The validation-selected Random Forest recorded 14.23% lower historical MAE than persistence. The paired uncertainty interval included zero.
- A six-view Streamlit dashboard presents historical errors, input timing and SHAP explanations for three experimental preview models.
