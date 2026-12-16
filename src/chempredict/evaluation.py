"""Separate development and locked scoring entry points."""

import json
import math
from pathlib import Path
from time import perf_counter

import numpy as np
import pandas as pd
from threadpoolctl import threadpool_limits

from .features import columns
from .ingest import digest
from .models import candidates, fit_predict
from .preprocess import cfg, externals, interim, out, processed, target

freeze = Path("selection.json")


def load(delay=0):
    return pd.read_parquet(processed / f"features{delay}.parquet"), pd.read_parquet(
        processed / "labels.parquet"
    )


def partition(x, labels, month):
    issue = x.at[month, "issue"]
    y = labels[issue].dropna()
    if (
        y.empty
        or y.index.max().to_period("M") >= issue.to_period("M")
        or issue >= month
    ):
        raise ValueError("Label timing")
    return x.loc[y.index], y, x.loc[[month]]


def walk(x, labels, months, spec):
    rows = []
    for m in months:
        train, y, one = partition(x, labels, m)
        pred, _ = fit_predict(spec, train, y, one)
        rows.append(
            {
                "month": m,
                "issue": one.issue.iloc[0],
                "last": one["last"].iloc[0],
                "prediction": pred,
                "n_train": len(y),
                "train_through": y.index.max(),
                "sd6": one.sd6.iloc[0],
            }
        )
    return pd.DataFrame(rows).set_index("month")


def score(p, truth):
    p = p.copy()
    p["actual"] = truth.reindex(p.index)
    if p.actual.isna().any():
        raise ValueError("No evaluation truth")
    p["error"] = p.actual - p.prediction
    p["hit"] = np.sign(p.actual - p["last"]) == np.sign(p.prediction - p["last"])
    return p


def metrics(p):
    e = p.error
    return {
        "n": len(p),
        "mae": e.abs().mean(),
        "rmse": np.sqrt((e**2).mean()),
        "direction_pct": 100 * p.hit.mean(),
        "bias": e.mean(),
        "lag1": e.autocorr() if len(e) > 2 else np.nan,
    }


def fingerprint():
    files = [
        "experiment.yaml",
        "sources.yaml",
        "snapshot.json",
        "EXPERIMENT_PROTOCOL.md",
        "uv.lock",
    ]
    return {f: digest(Path(f)) for f in files}


def development(x, labels):
    end = pd.Timestamp(cfg["selection_asof"])
    months = pd.date_range(*cfg["validation"], freq="MS")
    if months.max() >= end or end >= pd.Timestamp(cfg["test"][0]) - pd.Timedelta(
        days=1
    ):
        raise ValueError("Split overlap")
    x = x.loc[: months.max()]
    labels = labels.loc[: months.max(), labels.columns <= end]
    truth = labels[end]
    trials = []
    chosen = {}
    results = {}
    for name, grid in candidates():
        best = np.inf
        for spec in grid:
            start = perf_counter()
            p = score(walk(x, labels, months, spec), truth)
            row = metrics(p)
            trials.append(
                dict(
                    id=name,
                    spec=json.dumps(spec),
                    seconds=perf_counter() - start,
                    **row,
                )
            )
            if row["mae"] < best:
                best = row["mae"]
                chosen[name] = spec
                results[name] = p
        print(name, "validation MAE", round(best, 4), flush=True)
    return chosen, results, pd.DataFrame(trials)


@threadpool_limits.wrap(limits=2)
def tune():
    x, labels = load()
    chosen, res, trials = development(x, labels)
    winner = min(res, key=lambda k: metrics(res[k])["mae"])
    errors = res[winner].error.abs().sort_values()
    for i, key in enumerate(externals, 1):
        chosen[f"A{i:02}"] = {
            **chosen["E06"],
            "features": columns([k for k in externals if k != key]),
        }
    chosen["S01"] = chosen["E06"]
    selection = {
        "files": fingerprint(),
        "winner": winner,
        "models": chosen,
        "radius": float(errors.iloc[math.ceil(0.8 * (1 + len(errors))) - 1]),
    }
    if freeze.exists() and json.loads(freeze.read_text()) != selection:
        raise ValueError("Selection drift")
    trials.to_csv(out / "trials.csv", index=False)
    pd.concat(res, names=["id", "month"]).to_csv(out / "validation.csv")
    (out / "selection.json").write_text(json.dumps(selection, indent=2) + "\n")
    print("Selected", winner)


def locked():
    plan = json.loads(freeze.read_text())
    if plan["files"] != fingerprint():
        raise ValueError("Protocol drift")
    return plan


@threadpool_limits.wrap(limits=2)
def evaluate():
    plan = locked()
    x, labels = load()
    slow, _ = load(1)
    months = pd.date_range(*cfg["test"], freq="MS")
    truth = pd.read_parquet(interim / "market.parquet")[target]
    threshold = x.loc[x.index < cfg["validation"][0], "sd6"].median()
    results = {}
    stats = []
    for key, spec in plan["models"].items():
        start = perf_counter()
        p = score(walk(slow if key == "S01" else x, labels, months, spec), truth)
        p["regime"] = np.where(p.sd6 > threshold, "Elevated", "Lower")
        if key == plan["winner"]:
            p["lower"] = p.prediction - plan["radius"]
            p["upper"] = p.prediction + plan["radius"]
        results[key] = p
        stats.append(
            dict(
                id=key,
                family=spec["family"],
                seconds=perf_counter() - start,
                **metrics(p),
            )
        )
    table = pd.DataFrame(stats).set_index("id")
    table["gain_pct"] = 100 * (1 - table.mae / table.at["E01", "mae"])
    table.to_csv(out / "metrics.csv")
    pd.concat(results, names=["id", "month"]).to_csv(out / "backtest.csv")
    print(table.round(3))
