"""Training-only descriptive analysis. Latest revisions, for context only."""

import pandas as pd
import plotly.graph_objects as go

from .preprocess import cfg, interim, out, reports, target


def training():
    return (
        pd.read_parquet(interim / "market.parquet")
        .loc["2008":]
        .loc[lambda x: x.index < pd.Timestamp(cfg["validation"][0])]
    )


def lags(changes):
    return pd.DataFrame(
        {i: changes.shift(i).corrwith(changes[target]) for i in range(7)}
    )


def analyze():
    frame = training()
    pct = frame.pct_change(fill_method=None) * 100
    p = frame[target]
    fig = go.Figure()
    fig.add_scatter(x=p.index, y=p, name="US PPI")
    fig.add_scatter(x=p.index, y=p.rolling(12).mean(), name="Trailing year")
    fig.update_layout(template="plotly_white", title="Training history · 1982 = 100")
    fig.write_html(out / "history.html")
    tables = {
        "Coverage and missing counts": pd.DataFrame(
            {"available": frame.count(), "missing": frame.isna().sum()}
        ),
        "Monthly changes (%)": pct.describe().T,
        "PPI by year, including partial years": pd.DataFrame(
            {
                "level": p,
                "change": pct[target],
                "volatility": pct[target].rolling(12).std(),
            }
        )
        .groupby(p.index.year)
        .mean(),
        "Calendar month changes (%)": pct[target]
        .groupby(p.index.month)
        .agg(["count", "mean", "std"]),
        "Change correlations": pct.corr(),
        "Correlation with PPI change by indicator lag in months": lags(pct),
    }
    report = [
        "# Training history",
        "Revised observations for description only. See artifacts/history.html. No feature or model decisions based on held-out observations.",
        f"Level lag-one correlation {p.autocorr():.3f} vs {pct[target].autocorr():.3f} for changes. Persistence can inflate relationships in levels. Annual volatility differences suggest instability. Neither diagnostic establishes stationarity, a structural break or causation. Small seasonal cells are noisy.",
    ]
    for title, t in tables.items():
        report.extend(["## " + title, t.round(3).to_markdown()])
    (reports / "eda.md").write_text("\n\n".join(report) + "\n")


if __name__ == "__main__":
    analyze()
