"""Aggregate matched forecasts without any estimator selection."""

import numpy as np
import pandas as pd

from .evaluation import locked, metrics
from .preprocess import cfg, externals, out, reports


def paired(a, b):
    if not a.index.equals(b.index):
        raise ValueError("Unmatched dates")
    delta = (a.error.abs() - b.error.abs()).to_numpy()
    rng = np.random.default_rng(cfg["seed"])
    n = len(delta)
    start = rng.integers(0, n, (2000, (n + 5) // 6))
    indices = ((start[:, :, None] + np.arange(6)) % n).reshape(2000, -1)[:, :n]
    bounds = np.quantile(delta[indices].mean(axis=1), [0.025, 0.975])
    return [delta.mean(), *bounds]


def generate():
    selection = locked()
    win = selection["winner"]
    df = pd.read_csv(out / "backtest.csv", index_col="month")
    stats = pd.read_csv(out / "metrics.csv", index_col="id")
    val = pd.read_csv(out / "validation.csv", index_col="month")
    splits = {k: g for k, g in df.groupby("id")}
    perf = stats.drop(columns="seconds")
    perf["validation_mae"] = val.error.abs().groupby(val.id).mean()
    p = splits[win]
    coverage = p.actual.between(p.lower, p.upper).mean()
    pairs = (
        [(win, "E01")]
        + [(f"E{i:02}", f"E{i - 1:02}") for i in (4, 6, 8, 10)]
        + [(f"A{i:02}", "E06") for i in range(1, 6)]
        + [("S01", "E06")]
    )
    ci = pd.DataFrame(
        [[a, b, *paired(splits[a], splits[b])] for a, b in pairs],
        columns=["left", "right", "difference", "low", "high"],
    )
    ci.to_csv(out / "pairs.csv", index=False)
    regimes = pd.DataFrame(
        [
            {"id": k, "regime": r, **metrics(g)}
            for (k, r), g in df.groupby(["id", "regime"])
        ]
    )
    regimes.to_csv(out / "regimes.csv", index=False)

    def table(t, index=False):
        return t.to_markdown(index=index, floatfmt=".3f")

    content = [
        "# Matched expanding-window results",
        f"Selected {win} on validation. Test {cfg['test'][0]} through {cfg['test'][1]}. Metrics in index points except percent columns, n and lag-one error correlation. Bias is mean actual minus forecast.",
        table(perf.sort_index(), True),
        "## Paired differences",
        "Left minus right MAE. Negative favors left. Descriptive circular block bootstrap limits, six months per block. Multiple comparisons and drift preclude a reliable significance claim.",
        table(ci),
        "## Empirical band",
        f"Nominal 80%, {win} validation radius {selection['radius']:.3f}. Test coverage {coverage:.1%}, mean width {(p.upper - p.lower).mean():.3f}. Selection reuses calibration errors. No guarantee for subsequent months.",
        "## Five largest selected-model misses",
        table(
            p.loc[p.error.abs().nlargest(5).index, ["issue", "error", "regime"]], True
        ),
        "## Trailing volatility regimes",
        table(regimes),
    ]
    (reports / "performance.md").write_text("\n\n".join(content) + "\n")
    shap = pd.read_csv(out / "shap.csv")
    parts = [
        "# SHAP audit",
        "Final preview fits only. Global mean absolute attribution over training rows. Linear models use the whole transformed training background with independent masking. Trees use path frequencies. The base includes the last print for change models, held fixed. Importance can move between related oil series. Signed contributions describe fitted associations, without causal meaning.",
    ]
    for code, g in shap.groupby("id"):
        ext = g.feature.str.startswith(tuple(externals))
        parts.extend(
            [
                f"## {code}",
                f"Base {g.base.iloc[0]:.4f} + summed contributions {g.contribution.sum():.4f} = {g.prediction.iloc[0]:.4f} within rounding. External subtotal {g.loc[ext, 'contribution'].sum():.4f} points.",
                table(
                    g[["feature", "importance", "contribution"]].sort_values(
                        "importance", ascending=False
                    )
                ),
            ]
        )
    (reports / "explainability.md").write_text("\n\n".join(parts) + "\n")
