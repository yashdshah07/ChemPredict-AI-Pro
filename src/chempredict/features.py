"""Build each row independently of future data and outcomes."""

import numpy as np
import pandas as pd

from .preprocess import cfg, externals, interim, processed, reports, sources, target

# Confirmed exceptions and current release. See DATA_SOURCES.md.
published = {"2025-09": "2025-11-25", "2025-11": "2026-01-14", "2026-11": "2026-12-15"}


def inputs(v, issue, key, delay=0):
    # ALFRED month-end. GPR filenames can be ambiguous, so allow one extra month.
    risk = key == "GPR"
    boundary = issue - pd.offsets.MonthEnd(1) if risk else issue
    date = v.columns.asof(boundary)
    proxy = pd.isna(date)
    if proxy:
        date = v.columns[0]
    cutoff = issue.to_period("M") - 1 - int(risk) - delay
    x = v[date].loc[: cutoff.start_time].dropna()
    obs = x.index[-1]
    if proxy:
        available = obs + pd.offsets.MonthEnd(2 + int(risk))
    elif risk:
        # The archive month is a version label. Assume access only by issue.
        available = issue
    else:
        available = date
    publication = (
        pd.Timestamp(published.get(str(obs)[:7], pd.NaT)) if key == target else pd.NaT
    )
    if available > issue or obs >= issue or publication > issue:
        raise ValueError("Unavailable input")
    end = obs if key in (target, "GPR") else cutoff.start_time
    history = x.reindex(pd.date_range(end=end, periods=13, freq="MS"))
    return history, {
        "series": key,
        "observation": obs,
        "publication": publication,
        "available_by": available,
        "availability_assumed": proxy or risk,
        "vintage": date,
        "reconstructed": proxy,
        "value": x.iloc[-1],
        "unit": sources[key][2],
    }


def row(vault, month, issue, delay=0):
    if month.to_period("M") != issue.to_period("M") + 1:
        raise ValueError("Wrong horizon")
    data = {}
    audit = []
    for key, v in vault.items():
        x, meta = inputs(v, issue, key, delay if key != target else 0)
        audit.append(dict(issue=issue, month=month, **meta))
        if key == target:
            angle = 2 * np.pi * month.month / 12
            data.update(
                last=x.iloc[-1],
                prior=x.iloc[-2],
                mean6=x.tail(6).mean(),
                sd6=x.tail(6).std(),
                mom1=x.iloc[-1] / x.iloc[-2] - 1,
                mom3=x.iloc[-1] / x.iloc[-4] - 1,
                seasonal=x.get(month - pd.DateOffset(years=1)),
                sin=np.sin(angle),
                cos=np.cos(angle),
            )
        else:
            data[key + "_1m"] = x.iloc[-1] / x.iloc[-2] - 1
            data[key + "_3m"] = x.iloc[-1] / x.iloc[-4] - 1
    return data, audit


def build(delay=0):
    vault = {k: pd.read_parquet(interim / f"{k}.parquet") for k in sources}
    dates = pd.date_range(cfg["train_start"], "2027-01-01", freq="MS")
    rows = []
    records = []
    labels = {}
    for m in dates:
        issue = (
            m - pd.Timedelta(days=1)
            if m != dates[-1]
            else pd.Timestamp(cfg["preview_issue"])
        )
        data, audit = row(vault, m, issue, delay)
        rows.append(dict(month=m, issue=issue, **data))
        records.extend(audit)
        if issue >= vault[target].columns[0]:
            labels[issue] = vault[target][issue].reindex(dates).where(dates < issue)
    x = pd.DataFrame(rows).set_index("month")
    if x[["last", "seasonal"]].isna().any().any():
        raise ValueError("Missing baseline")
    x.to_parquet(processed / f"features{delay}.parquet")
    if delay == 0:
        pd.DataFrame(labels).to_parquet(processed / "labels.parquet")
        log = pd.DataFrame(records)
        log.to_parquet(processed / "availability.parquet")
        pub = vault[target].apply(lambda r: r.first_valid_index(), axis=1)
        pub.loc["2016":].rename("first_seen_by").to_csv(interim / "release_bounds.csv")
        delayed = log[
            (log.series == target)
            & (log.observation + pd.offsets.MonthEnd(2) < log.issue)
        ]
        quality = reports / "quality.md"
        quality.write_text(quality.read_text().split("\n## Forecast design")[0])
        with quality.open("a") as f:
            f.write(
                "\n## Forecast design\n\n"
                + log.groupby("series")
                .reconstructed.agg(["size", "sum"])
                .rename(columns={"sum": "proxy rows"})
                .to_markdown()
                + "\n\nDelayed PPI origins\n\n"
                + delayed[["issue", "observation", "available_by"]]
                .astype(str)
                .to_markdown(index=False)
                + "\n\nMissing feature counts before fold-local median replacement\n\n"
                + x.isna().sum().to_frame("missing").to_markdown()
                + "\n"
            )
    return x


history = ["last", "prior", "mean6", "sd6", "mom1", "mom3", "seasonal", "sin", "cos"]


def columns(keys=externals):
    return history + [k + s for k in keys for s in ("_1m", "_3m")]
