# Acceptance checklist

**CONDITIONALLY APPROVED** for retrospective local research at the audited baseline 41c088c with corrections incorporated in v1.0.0. [Full audit and severity register](independent_final_audit.md).

|Gate|Status|Evidence and limits|
|---|---|---|
|Isolation and checkpoint|Pass|Clean initial main at 41c088ce67b3ed27e67ecd8f8d69de3b3105123f. No remote or tracked raw data, venv or joblib objects. Work confined to this project.|
|Selection|Pass with qualification|3ae5dec and 30 replayed trials support E08. No evidence of post-test tuning. Unlogged behavior cannot be excluded.|
|Inputs and lock|Pass after retry|67/67 raw checksums from both local and independent network inputs. Wrong-date response rejected on first attempt.|
|Vintage fidelity|Conditional|655 ALFRED historical series-issues, five preview snapshot entries, 465 reconstructed non-GPR entries, 163 GPR proxies and 62 archived GPR entries. Public GPR release timestamps remain incomplete.|
|Leakage and alignment|Pass within assumptions|132 label columns and both feature matrices independently checked. Future perturbations passed. Positive controls demonstrate reconstruction sensitivity.|
|Metrics and all configurations|Pass with corrections|864 predictions, 16 IDs × 54 months. E10 RMSE 14.829, E06 gain 22.55%. No verifiable star explanation.|
|External indicators|Descriptive only|All four sample MAEs lower. No robust familywise separation from zero. Five Ridge omissions and S01 checked.|
|Uncertainty|Conditional|Rank 56 of 69 validation errors. 41/54 covered at mean width 28.322 points. No guarantee.|
|Early preview|Conditional|December 16, 2026 E08 for January 2027, 319.788. No incomplete December data. Separate issuance convention.|
|SHAP|Pass|Three reloaded models, 19 features each, training and local checks within 0.001.|
|Dashboard|Pass with limitations|[Six views, 16 screenshots, downloads, source checks and mobile review](dashboard_review.md).|
|Reproduction|Pass|33/33 original and 42/42 final tests. Ruff passes. Seven deterministic outputs match on cached and recovered data. Local evidence in artifacts/acceptance.|
|Portfolio|Qualified|[Claim classifications and three bullets](resume_claims_verified.md). Independent proficiency requires demonstration.|
|Independent comparison|Pass|[Results-free package](../comparison_package/README.md). Recovery URLs checked. No implementation, predictions, models or results transferred.|
|Release boundary|Pass|No design or selection changes, no new holdout or external publication. Audit evidence included in the frozen local release.|

## Owner acceptance and release freeze · v1.0.0

All five development milestones and the independent technical audit are complete. The project owner personally approved the dashboard design, layout, visual identity and user experience, reviewed and accepted the scientific limitations, and authorized the local release. The project is accepted as an AI-assisted retrospective ML research application for portfolio use. The independent scientific assessment remains **CONDITIONALLY APPROVED**. Full point-in-time certification is outside this acceptance. No further development is required for v1.0.0. Future changes require separate version authorization. See [release notes](../RELEASE_NOTES.md).
