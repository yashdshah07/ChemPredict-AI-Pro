"""Read-only views of the locked study."""

import json
from pathlib import Path

import pandas as pd
import plotly.graph_objects as go
import streamlit as st
import yaml

A = Path("artifacts")
I = Path("data/interim")
P = Path("data/processed")
T = "WPU0614"
S = yaml.safe_load(Path("sources.yaml").read_text())
ink = "#153b50"
green = "#008574"
amber = "#c17729"
red = "#b64e36"
families = {
    "forest": "Random Forest",
    "linear": "Linear regression",
    "ridge": "Ridge",
    "xgb": "XGBoost",
    "persistence": "Persistence",
    "seasonal": "Seasonal",
}
pages = [
    "Market overview",
    "Historical analysis",
    "Forecasting",
    "Model performance",
    "Explainable AI",
    "Data & methodology",
]
icons = [
    "space_dashboard",
    "query_stats",
    "timeline",
    "leaderboard",
    "account_tree",
    "database",
]


def html(s):
    st.markdown(s, unsafe_allow_html=True)


def heading(s, note=""):
    html(f'<div class="card-title">{s}</div><div class="muted">{note}</div>')


def plot(fig, height=330):
    fig.update_layout(
        height=height,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin={"l": 5, "r": 12, "t": 8, "b": 4},
        font={"family": "Arial", "color": "#526b78", "size": 12},
        hovermode="x unified",
        legend={"orientation": "h", "y": -0.15, "x": 0},
        hoverlabel={"bgcolor": "white"},
    )
    fig.update_yaxes(gridcolor="#e3ebee", zerolinecolor="#9cb1b7", automargin=True)
    fig.update_xaxes(showgrid=False, automargin=True)
    st.plotly_chart(
        fig, theme=None, config={"displayModeBar": False, "responsive": True}
    )


def line(items, area=False, height=320):
    fig = go.Figure()
    for j, (name, x, color) in enumerate(items):
        fig.add_scatter(
            x=x.index,
            y=x,
            name=name,
            mode="lines",
            line={
                "color": color,
                "width": 2.4 if j == 0 else 1.8,
                "dash": "dot" if j else "solid",
            },
            fill="tozeroy" if area and not j else None,
            fillcolor="rgba(0,133,116,.07)",
            hovertemplate="%{y:.3f}",
        )
    if area:
        x = items[0][1]
        span = max(x.max() - x.min(), 1)
        fig.update_yaxes(range=[x.min() - span * 0.12, x.max() + span * 0.12])
    fig.update_layout(showlegend=len(items) > 1)
    plot(fig, height)


def spark(x):
    y = x.values
    pts = " ".join(
        f"{i * 100 / (len(y) - 1):.2f},{32 - 28 * (v - y.min()) / (y.max() - y.min() + 1e-8):.2f}"
        for i, v in enumerate(y)
    )
    return f'<svg viewBox="0 0 100 36"><polyline points="{pts}" stroke="{green if y[-1] >= y[0] else red}" stroke-width="2" fill="none"/></svg>'


def delta(v):
    return f'<span class="{"up" if v >= 0 else "down"}">{v:+.2%}</span>'


def tickers(m):
    rows = ""
    for k in list(S)[1:]:
        name, _, unit, _ = S[k]
        x = m[k].dropna()
        rows += f'<div class="ticker"><div><strong>{name}</strong><div class="muted">{unit}</div></div>{spark(x.tail(12))}<div class="num">{x.iloc[-1]:,.2f}<br>{delta(x.iloc[-1] / x.iloc[-2] - 1)}</div></div>'
    html(rows)


def cards(entries):
    for col, (label, value) in zip(st.columns(len(entries)), entries):
        col.metric(label, value, border=True)


def download(d, label, file):
    st.download_button(
        label,
        d.to_csv(index=False),
        file + ".csv",
        "text/csv",
        icon=":material/download:",
    )


def overview(m, preview, w, stats):
    p = m[T].dropna()
    date = p.index[-1].strftime("%B %Y")
    a, b = st.columns([1.58, 1], gap="medium")
    with a, st.container(border=True):
        heading(
            "Basic organic chemicals",
            "US producer price index &nbsp; / &nbsp; 1982 = 100",
        )
        html(
            f'<div class="big">{p.iloc[-1]:.3f} &nbsp;{delta(p.iloc[-1] / p.iloc[-2] - 1)} <span class="muted">MoM</span></div>'
        )
        period = (
            st.segmented_control(
                "History",
                ["1Y", "3Y", "5Y", "10Y", "All"],
                default="5Y",
                label_visibility="collapsed",
            )
            or "5Y"
        )
        line(
            [("PPI", p if period == "All" else p.tail(int(period[:-1]) * 12), green)],
            True,
            262,
        )
        html(
            '<div class="strip">'
            + "".join(
                f'<div><div class="muted">{k}</div><b>{v}</b></div>'
                for k, v in [
                    ("Observation", date),
                    ("12M low", f"{p.tail(12).min():.2f}"),
                    ("12M high", f"{p.tail(12).max():.2f}"),
                    ("YoY", f"{p.iloc[-1] / p.iloc[-13] - 1:+.2%}"),
                ]
            )
            + "</div>"
        )
    with b, st.container(border=True):
        heading(
            "Market indicators", f"{date} &nbsp; / &nbsp; Monthly change · 12M trend"
        )
        tickers(m)
    with st.container(border=True):
        heading(
            "Experimental early preview",
            f"{families[stats.loc[w, 'family']]} · {w} &nbsp; / &nbsp; Early estimate for {preview.month:%B %Y}",
        )
        cards(
            [
                ("Forecast · points", f"{preview.prediction:.2f}"),
                ("From last print", f"{preview.prediction - preview['last']:+.2f}"),
                ("Month-end test MAE", f"{stats.at[w, 'mae']:.2f}"),
                ("Month-end tests", int(stats.at[w, "n"])),
            ]
        )
        st.caption(
            "Historical scores apply to month-end forecasts. Early issues have not been evaluated."
        )
    st.caption(
        "BLS via FRED · Monthly, unadjusted. Daily markets use monthly means. Historical data can be revised. See Data & methodology for publication details."
    )

    with st.expander("Latest source observations & update times"):
        st.caption(
            "Raw daily prints may be newer than the completed monthly averages. File timestamps give source freshness. Publication timing is documented under Data & methodology."
        )
        st.dataframe(pd.read_csv(I / "prints.csv"), hide_index=True)


def history(m):
    k = st.selectbox("Series", list(S), format_func=lambda k: S[k][0])
    dates = st.slider(
        "Observation window",
        m.index[0].date(),
        m.index[-1].date(),
        (m.index[-121].date(), m.index[-1].date()),
        format="MMM YYYY",
    )
    sub = m.loc[str(dates[0]) : str(dates[1])]
    if len(sub) < 13:
        st.info("Select at least 13 months for these diagnostics.")
        return
    with st.container(border=True):
        mode = st.segmented_control(
            "Measure", ["Level", "Monthly change (%)"], default="Level"
        )
        x = sub[k] if mode == "Level" else sub[k].pct_change(fill_method=None) * 100
        heading(S[k][0], S[k][2] if mode == "Level" else "Percent")
        line(
            [
                ("Observed", x, green),
                ("Trailing six months", x.rolling(6).mean(), amber),
            ],
            height=250,
        )
    a, b = st.columns(2)
    r = sub.pct_change(fill_method=None).rename(
        columns=dict(zip(S, ["PPI", "Brent", "WTI", "FX", "Gas", "GPR"]))
    )
    with a, st.container(border=True):
        heading("Monthly change correlations", "Pairwise observations")
        plot(
            go.Figure(
                go.Heatmap(
                    z=r.corr(),
                    x=r.columns,
                    y=r.columns,
                    zmin=-1,
                    zmax=1,
                    colorscale=[[0, red], [0.5, "#f8fafb"], [1, green]],
                    texttemplate="%{z:.2f}",
                    showscale=False,
                )
            )
        )
    with b, st.container(border=True):
        heading("Lag relationships", "Indicator change leading PPI change")
        lag = st.slider("Lead in months", 0, 12, 2)
        v = r.shift(lag).corrwith(r.PPI).iloc[1:]
        plot(
            go.Figure(go.Bar(x=v.index, y=v, marker_color=ink)).update_yaxes(
                range=[-1, 1]
            ),
            238,
        )
    st.caption(
        "Revised data for descriptive analysis. Correlations do not establish causation."
    )


def forecast(m, preview, w, stats, bt):
    v = stats.loc[w]
    cards(
        [
            (f"{preview.month:%b %Y} · preview", f"{preview.prediction:.3f}"),
            ("Latest PPI", f"{preview['last']:.3f}"),
            ("Selected model", w + " · " + families[v.family]),
        ]
    )
    st.caption(
        f"Experimental early preview issued {preview.issue:%d %b %Y} · US index points. Month-end accuracy and coverage do not validate this earlier timing."
    )
    a, b = st.columns([1.4, 1])
    with a, st.container(border=True):
        heading(
            "Observed benchmark and preview",
            "December is unobserved. No interpolation.",
        )
        x = m[T].tail(24)
        fig = go.Figure(go.Scatter(x=x.index, y=x, name="Observed", line_color=ink))
        fig.add_scatter(
            x=[preview.month],
            y=[preview.prediction],
            name="Early forecast",
            mode="markers",
            marker={"symbol": "diamond", "size": 13, "color": amber},
        )
        plot(fig, 275)
    with b, st.container(border=True):
        heading(
            "Inputs at issue",
            "Latest eligible reference periods · no partial December data",
        )
        d = pd.read_parquet(P / "availability.parquet")
        d = d[d.issue == preview.issue].copy()
        d["Series"] = d.series.map(lambda s: S[s][0])
        d["Month"] = d.observation.dt.strftime("%b %Y")
        st.dataframe(
            d[["Series", "Month", "value"]].rename(columns={"value": "Value"}),
            hide_index=True,
        )
        st.caption(
            f"Inputs available by {preview.issue:%d %b %Y}. Access by issue is assumed for the {d.loc[d.series == 'GPR', 'vintage'].item():%b %Y} GPR archive."
        )
        publication = d.loc[d.series == T, "publication"].item()
        if pd.notna(publication):
            st.caption(f"Latest PPI dissemination on {publication:%d %b %Y} via FRED.")
    g = bt[bt.id == w].set_index("month")
    with st.container(border=True):
        coverage = g.actual.between(g.lower, g.upper).mean()
        heading(
            "Historical month-end errors",
            f"Nominal 80% validation band · {coverage:.1%} covered over {len(g)} tests · mean width {(g.upper - g.lower).mean():.2f} points · no guarantee",
        )
        plot(
            go.Figure(
                go.Bar(
                    x=g.index,
                    y=g.error,
                    marker_color=[green if e >= 0 else red for e in g.error],
                    name="Actual − forecast",
                )
            ),
            220,
        )
    export = preview.to_frame().T.rename_axis("id").reset_index()
    export["status"] = "Experimental early preview"
    download(export, "Export selected forecast", "preview")


def performance(stats, w, bt):
    code = st.selectbox(
        "Backtest",
        stats.index,
        index=stats.index.get_loc(w),
        format_func=lambda k: f"{k} · {families[stats.at[k, 'family']]}",
    )
    v = stats.loc[code]
    cards(
        [
            ("MAE", f"{v.mae:.3f}"),
            ("RMSE", f"{v.rmse:.3f}"),
            ("Direction", f"{v.direction_pct:.1f}%"),
            ("MAE gain vs persistence", f"{v.gain_pct:+.2f}%"),
        ]
    )
    g = bt[bt.id == code].set_index("month")
    with st.container(border=True):
        heading(
            f"{int(v.n)} expanding-window forecasts",
            f"Selected by validation · {w}. Positive residual means underprediction.",
        )
        line(
            [
                ("Observed", g.actual, ink),
                ("Forecast", g.prediction, green),
                ("Persistence", g["last"], amber),
            ],
            height=270,
        )
        plot(
            go.Figure(
                go.Bar(x=g.index, y=g.error, name="Residual", marker_color=green)
            ),
            140,
        )
    heading(
        "All experiments",
        "E01–10 primary · A01–05 drop Brent, WTI, FX, gas, GPR respectively · S01 adds a month of delay to Ridge inputs",
    )
    st.dataframe(stats.drop(columns="seconds").round(3))
    c1, c2 = st.columns(2)
    with c1:
        download(bt, "Export backtest", "backtest")
    with c2:
        download(stats.reset_index(), "Export metrics", "metrics")


def feature_name(name):
    base, _, span = name.partition("_")
    if base in S:
        return f"{S[base][0]} · {span}"
    return {
        "last": "Latest PPI",
        "prior": "Previous PPI",
        "mean6": "6M average",
        "sd6": "6M deviation",
        "seasonal": "Year-ago PPI",
        "mom1": "PPI · 1m",
        "mom3": "PPI · 3m",
        "sin": "Season · sine",
        "cos": "Season · cosine",
    }.get(name, name)


def explain(stats, w):
    d = pd.read_csv(A / "shap.csv")
    key = st.selectbox(
        "Preview model",
        d.id.unique(),
        format_func=lambda k: f"{k} · {families[stats.at[k, 'family']]}",
    )
    g = d[d.id == key]
    cards(
        [
            ("Reference incl. last print", f"{g.base.iloc[0]:.3f}"),
            ("Net contribution", f"{g.contribution.sum():+.3f}"),
            ("Preview", f"{g.prediction.iloc[0]:.3f}"),
        ]
    )
    for col, (var, title, note) in zip(
        st.columns(2),
        [
            ("importance", "Global importance", "Mean absolute SHAP · training rows"),
            ("contribution", "Individual forecast", "Signed SHAP · index points"),
        ],
    ):
        with col, st.container(border=True):
            heading(title, note)
            r = g.sort_values(var, key=abs).tail(10)
            fig = go.Figure(
                go.Bar(
                    y=r.feature.map(feature_name),
                    x=r[var],
                    orientation="h",
                    marker_color=[green if x >= 0 else red for x in r[var]],
                )
            )
            plot(fig, 345)
    st.caption(
        "Top ten features by absolute magnitude. Change features use fractional returns. Related predictors share attribution. These explanations describe model behavior and cannot establish cause."
    )
    heading("History vs external indicators", "Test MAE in points · smaller is better")
    st.dataframe(
        pd.DataFrame(
            [
                {
                    "Model": families[stats.at[f"E{i:02}", "family"]],
                    "History": stats.at[f"E{i:02}", "mae"],
                    "Augmented": stats.at[f"E{i + 1:02}", "mae"],
                }
                for i in (3, 5, 7, 9)
            ]
        ),
        hide_index=True,
    )
    with st.expander("All feature contributions"):
        st.dataframe(g, hide_index=True)


def methodology():
    st.markdown(
        Path("DATA_SOURCES.md")
        .read_text()
        .replace("# Source register", "### Source register")
    )
    with st.expander("Retrieval and update dates"):
        d = json.loads(Path("retrieval.json").read_text())
        st.dataframe(pd.DataFrame([d[k] for k in d if "-" not in k]), hide_index=True)
    with st.expander("Forecast protocol"):
        st.markdown(Path("EXPERIMENT_PROTOCOL.md").read_text())
    with st.expander("Known limitations"):
        st.markdown(Path("reports/limitations.md").read_text())
    st.code("make setup\nmake all\nmake test\nmake dashboard", language="shell")
    st.caption(
        "Exact reproduction needs matching archived bytes. See README.md for snapshot handling."
    )


def navigate(name):
    st.session_state.page = name


def render():
    html("<style>" + Path(__file__).with_name("style.css").read_text() + "</style>")
    required = [
        A / "shap.csv",
        A / "backtest.csv",
        A / "metrics.csv",
        A / "preview.csv",
        P / "availability.parquet",
        I / "prints.csv",
        I / "market.parquet",
        Path("selection.json"),
    ]
    missing = [
        path.name for path in required if not path.is_file() or not path.stat().st_size
    ]
    if missing:
        st.info(
            "Study incomplete. Run make all from the project root. Missing or empty files include "
            + ", ".join(missing)
        )
        return
    plan = json.loads(Path("selection.json").read_text())
    w = plan["winner"]
    m = pd.read_parquet(I / "market.parquet").loc["2008":]
    stats = pd.read_csv(A / "metrics.csv", index_col="id")
    bt = pd.read_csv(A / "backtest.csv", parse_dates=["month", "issue"])
    preview = (
        pd.read_csv(A / "preview.csv", parse_dates=["month", "issue"])
        .set_index("id")
        .loc[w]
    )
    page = st.session_state.setdefault("page", pages[0])
    with st.sidebar:
        html(
            '<div class="brand"><svg width="32" height="36" viewBox="0 0 32 36"><path d="M16 2L30 10V26L16 34L2 26V10Z M2 23L11 15L18 21L30 11" fill="none" stroke="#58dbc0" stroke-width="2.6"/></svg>ChemPredict <b>AI PRO</b></div><div class="side-label">Workspace</div>'
        )
        for item, icon in zip(pages, icons):
            st.button(
                item,
                icon=f":material/{icon}:",
                type="primary" if item == page else "tertiary",
                width="stretch",
                on_click=navigate,
                args=(item,),
            )
        html(
            '<div class="sidebar-foot">RESEARCH SERIES<br><b style="color:white">WPU0614 &nbsp; / &nbsp; US PPI</b><br>Monthly · 1982 = 100<br>Local snapshot</div>'
        )
    html(
        f'<div class="head"><div><div class="eyebrow">Commodity research &nbsp; / &nbsp; United States</div><h1>{page}</h1></div><div class="asof">Snapshot &nbsp; <b>{preview.issue:%d %b %Y}</b></div></div>'
    )
    match pages.index(page):
        case 0:
            overview(m, preview, w, stats)
        case 1:
            history(m)
        case 2:
            forecast(m, preview, w, stats, bt)
        case 3:
            performance(stats, w, bt)
        case 4:
            explain(stats, w)
        case 5:
            methodology()
