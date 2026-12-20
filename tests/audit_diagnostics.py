"""Independent diagnostics for this snapshot. Run manually with the locked interpreter."""

from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import shap

a = Path("artifacts")
p = Path("data/processed")
bt = pd.read_csv(a / "backtest.csv")
err = (bt.actual - bt.prediction).abs().groupby([bt.month, bt.id]).first().unstack()
stats = []
for code, group in bt.groupby("id", sort=False):
    e = group.actual - group.prediction
    hits = (
        np.sign(group.actual - group["last"])
        == np.sign(group.prediction - group["last"])
    ).sum()
    stats.append(
        [
            code,
            len(e),
            abs(e).mean(),
            np.sqrt(np.mean(e**2)),
            hits,
            100 * hits / len(e),
            100 * (1 - abs(e).mean() / err.E01.mean()),
        ]
    )
print(
    pd.DataFrame(
        stats, columns=["ID", "n", "MAE", "RMSE", "hits", "dir%", "gain%"]
    ).to_markdown(index=False, floatfmt=".5f")
)
pairs = pd.read_csv(a / "pairs.csv")
for block, count in [(6, 2000), (3, 50000), (6, 50000), (12, 50000)]:
    n = len(err)
    start = np.random.default_rng(42).integers(
        n, size=(count, (n + block - 1) // block)
    )
    idx = np.concatenate(
        [(s[:, None] + np.arange(block)) % n for s in start.T], axis=1
    )[:, :n]
    print("block", block, "replicates", count)
    for r in pairs.itertuples():
        d = (err[r.left] - err[r.right]).to_numpy()
        sims = d[idx].mean(axis=1)
        lo, hi = np.quantile(sims, [0.025, 0.975])
        if count == 2000:
            np.testing.assert_allclose(
                [d.mean(), lo, hi], [r.difference, r.low, r.high]
            )
        elif r.left not in ["E04", "E06", "E08", "E10"] or r.right == "E01":
            continue
        simultaneous = np.quantile(sims, [0.00625, 0.99375])
        print(
            r.left,
            r.right,
            *np.round(
                [
                    d.mean(),
                    -100 * d.mean() / err[r.right].mean(),
                    lo,
                    hi,
                    *simultaneous,
                ],
                5,
            ),
        )
t = pd.read_csv("reports/validation_trials.csv")
replay = a / "acceptance/clean/artifacts"
if replay.exists():
    pd.testing.assert_frame_equal(
        t.drop(columns="seconds"),
        pd.read_csv(replay / "trials.csv").drop(columns="seconds"),
    )
print(t.groupby("id").mae.min())
x = pd.read_parquet(p / "features0.parquet")
y = pd.read_parquet(p / "labels.parquet")
preview = x.iloc[[-1]]
train = x.loc[y.iloc[:, -1].dropna().index]
print("training rows", len(train))
values = pd.read_csv(a / "shap.csv")
for code, g in values.groupby("id"):
    pipe = joblib.load(a / f"{code}.joblib")
    cols = list(pipe.feature_names_in_)
    assert cols == g.feature.tolist()
    np.testing.assert_allclose(preview[cols].values[0], g.input)
    z = pipe[:-1].transform(pd.concat([train, preview])[cols])
    pred = pipe[-1].predict(z).astype(float)
    if replay.exists():
        fresh = joblib.load(replay / f"{code}.joblib")
        np.testing.assert_allclose(
            fresh.predict(pd.concat([train, preview])[cols]), pred, rtol=0, atol=1e-8
        )
    if code == "E06":
        center = z[:-1].mean(axis=0)
        phi = (z - center) * pipe[-1].coef_
        base = float(pipe[-1].predict(center[None, :])[0])
    elif code == "E10":
        import xgboost as xgb

        raw = (
            pipe[-1]
            .get_booster()
            .predict(xgb.DMatrix(z, nthread=2), pred_contribs=True)
        )
        phi, base = raw[:, :-1], float(raw[0, -1])
    else:
        tree = shap.TreeExplainer(pipe[-1], feature_perturbation="tree_path_dependent")
        phi = tree.shap_values(z)
        base = float(tree.expected_value[0])
    offset = preview["last"].item()
    np.testing.assert_allclose(phi[-1], g.contribution, atol=1e-5)
    np.testing.assert_allclose(abs(phi[:-1]).mean(axis=0), g.importance, atol=1e-5)
    np.testing.assert_allclose(base + offset, g.base, rtol=0, atol=0.0001)
    np.testing.assert_allclose(pred[-1] + offset, g.prediction, rtol=0, atol=0.0001)
    residual = np.max(np.abs(base + phi.sum(axis=1) - pred))
    assert residual < 0.001
    print(code, base + offset, phi[-1].sum(), pred[-1] + offset, residual)
