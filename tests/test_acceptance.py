"""Audit the frozen sample independently of the pipeline's scoring helpers."""

import io
import json
import tarfile
from hashlib import sha256
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from chempredict.evaluation import partition, walk
from chempredict.features import row

raw = Path("data/raw")
files = Path("artifacts")
dates = pd.date_range("2022-01", "2026-06", freq="MS")
plan = json.loads(Path("selection.json").read_text())
keys = ["WPU0614", "DCOILBRENTEU", "DCOILWTICO", "DEXINUS", "DHHNGSP", "GPR"]
pytestmark = pytest.mark.skipif(
    not (files / "shap.csv").exists(), reason="requires completed pipeline"
)


def read(name):
    return pd.read_parquet(f"data/processed/{name}.parquet")


def vault():
    return {k: pd.read_parquet(f"data/interim/{k}.parquet") for k in keys}


def test_raw_to_vintages():
    hashes = json.loads(Path("snapshot.json").read_text())
    meta = json.loads(Path("retrieval.json").read_text())
    assert len(hashes) == 67 and hashes.keys() == meta.keys()
    matrices = vault()
    times = {}
    for name, digest in hashes.items():
        archive = "-" in name
        path = raw / ("vintages" if archive else "20261216") / name
        assert sha256(path.read_bytes()).hexdigest() == digest == meta[name]["sha256"]
        key = name.split("-")[0].split(".")[0]
        matrix = matrices[key]
        if name.endswith(".xz"):
            with tarfile.open(path) as tar:
                for member in tar:
                    if not (
                        member.name.startswith("data_gpr_export_")
                        and member.name.endswith(".dta")
                    ):
                        continue
                    date = (
                        pd.to_datetime(member.name[-10:-4], format="%Y%m")
                        + pd.offsets.MonthEnd()
                    )
                    if date > pd.Timestamp("2026-11-30"):
                        continue
                    with pd.io.stata.StataReader(
                        io.BytesIO(tar.extractfile(member).read())
                    ) as reader:
                        assert date not in times
                        times[date] = pd.to_datetime(
                            reader.time_stamp.strip(), format="%d %b %Y %H:%M"
                        )
                        s = (
                            reader.read(columns=["month", "GPR"])
                            .dropna()
                            .set_index("month")
                            .GPR
                        )
                        np.testing.assert_allclose(
                            matrix[date], s.reindex(matrix.index)
                        )
            continue
        if key == "GPR":
            d = (
                pd.read_stata(path, columns=["month", "GPR"])
                .dropna()
                .set_index("month")
            )
        else:
            d = pd.read_csv(path, index_col=0, parse_dates=True, na_values=["."])
        assert d.index.is_unique and d.index.is_monotonic_increasing
        if archive:
            d.columns = pd.to_datetime([c.split("_")[-1] for c in d], format="%Y%m%d")
            for col in d:
                assert d[col].last_valid_index() <= col
        else:
            d.columns = [pd.Timestamp("2026-12-16")]
        if key not in ("GPR", "WPU0614"):
            grouped = d.groupby(d.index.to_period("M"))
            d = grouped.mean().where(grouped.count() >= 15)
            d.index = d.index.to_timestamp()
        np.testing.assert_allclose(matrix[d.columns], d.reindex(matrix.index))
    a = read("availability")
    assert len(a) == 1350
    for k, v in matrices.items():
        cal = pd.date_range("2016-01-31", "2026-11-30", freq="ME")
        if k == "GPR":
            cal = cal[cal >= "2021-10"].difference([pd.Timestamp("2022-02-28")])
            assert set(cal) == times.keys()
        assert v.columns[:-1].equals(cal)
        for r in a[a.series == k].itertuples():
            bound = (
                r.issue
                if k != "GPR"
                else r.month - pd.DateOffset(months=1) - pd.Timedelta(days=1)
            )
            eligible = v.columns[v.columns <= bound]
            assert r.reconstructed == (len(eligible) == 0)
            assert r.availability_assumed == (r.reconstructed or k == "GPR")
            assert r.vintage == (eligible[-1] if len(eligible) else cal[0])
            if k == "GPR" and not r.reconstructed:
                # Archive name alone does not establish even the file creation date.
                assert times[r.vintage].normalize() <= r.available_by <= r.issue
            cap = r.month - pd.DateOffset(months=3 if k == "GPR" else 2)
            s = v.loc[:cap, r.vintage].dropna()
            assert r.observation == s.index[-1] and r.value == s.iloc[-1]


def test_all_folds_and_rolling_endpoints():
    y = read("labels")
    v = vault()
    for delay in [0, 1]:
        x = read(f"features{delay}")
        for m, r in x.iterrows():
            assert r.issue == (
                m - pd.Timedelta(days=1)
                if m.year < 2027
                else pd.Timestamp("2026-12-16")
            )
            if not delay and r.issue in y:
                expected = v["WPU0614"].loc["2008-05":, r.issue].dropna()
                known = partition(x, y, m)[1]
                pd.testing.assert_series_equal(known, expected, check_freq=False)
            for k, t in v.items():
                b = (
                    m - pd.DateOffset(months=1) - pd.Timedelta(days=1)
                    if k == "GPR"
                    else r.issue
                )
                issue = max(t.columns[t.columns <= b], default=t.columns[0])
                end = m - pd.DateOffset(
                    months=2 + int(k == "GPR") + delay * (k != "WPU0614")
                )
                s = t.loc[:end, issue]
                if k == "WPU0614":
                    s = s.loc[: s.last_valid_index()]
                    assert r["last"] == s.iloc[-1] and r.prior == s.iloc[-2]
                    assert r.seasonal == s.at[m - pd.DateOffset(years=1)]
                    np.testing.assert_allclose(
                        [r.mean6, r.sd6],
                        [np.mean(s.values[-6:]), np.std(s.values[-6:], ddof=1)],
                    )
                elif k == "GPR":
                    s = s.loc[: s.last_valid_index()]
                for j in [1, 3]:
                    field = f"mom{j}" if k == "WPU0614" else f"{k}_{j}m"
                    np.testing.assert_allclose(
                        r[field], s.iloc[-1] / s.iloc[-1 - j] - 1
                    )


def test_future_mutation():
    v = vault()
    x = read("features0")
    y = read("labels")
    for m in pd.to_datetime(["2022-01-01", "2022-04-01", "2026-01-01", "2027-01-01"]):
        issue = x.at[m, "issue"]
        changed = {k: t.copy() for k, t in v.items()}
        for k, t in changed.items():
            t.loc[
                :, t.columns > (issue - pd.offsets.MonthEnd() if k == "GPR" else issue)
            ] = 1e6
            t.loc[t.index > m - pd.DateOffset(months=2 + int(k == "GPR")), :] = -1e6
        for delay in [0, 1]:
            assert row(changed, m, issue, delay) == row(v, m, issue, delay)
        altered = x.copy()
        altered.loc[x.index > m, x.columns != "issue"] = 1e6
        future = y.copy()
        future.loc[:, y.columns > issue] = -1e6
        for code in ("E06", "E08", "E10"):
            spec = plan["models"][code]
            pd.testing.assert_frame_equal(
                walk(x, y, [m], spec), walk(altered, future, [m], spec)
            )


def test_proxy_revision_exposure():
    v = vault()
    m = pd.Timestamp("2019-01-01")
    issue = m - pd.Timedelta(days=1)
    before = row(v, m, issue)[0]
    risk = v["GPR"]
    assert risk.columns.min() > issue
    risk.loc["2018-10-01", risk.columns.min()] += 10
    after = row(v, m, issue)[0]
    assert before["GPR_1m"] != after["GPR_1m"]


def test_selection_and_scores():
    trials = pd.read_csv("reports/validation_trials.csv")
    assert len(trials) == 30 and trials.n.eq(69).all()
    best = trials.loc[trials.groupby("id").mae.idxmin()].set_index("id")
    assert best.mae.idxmin() == plan["winner"] == "E08"
    for k, s in best.spec.items():
        assert json.loads(s) == plan["models"][k]
    bt = pd.read_csv(
        files / "backtest.csv", parse_dates=["month", "issue", "train_through"]
    )
    val = pd.read_csv(
        files / "validation.csv", parse_dates=["month", "issue", "train_through"]
    )
    metrics = pd.read_csv(files / "metrics.csv", index_col="id")
    assert len(bt) == 864 and set(bt.id) == set(metrics.index) == plan["models"].keys()
    assert len(val) == 690 and set(val.id) == set(best.index)
    y = read("labels")
    last = read("features0")
    truth = pd.read_csv(
        raw / "20261216/WPU0614.csv", index_col=0, parse_dates=True
    ).WPU0614
    for frame, months, actual, report in [
        (
            val,
            pd.date_range("2016-02", "2021-10", freq="MS"),
            y[pd.Timestamp("2021-11-30")],
            best,
        ),
        (bt, dates, truth, metrics),
    ]:
        for k, g in frame.groupby("id"):
            assert pd.DatetimeIndex(g.month).equals(months)
            assert pd.DatetimeIndex(g.issue).equals(months - pd.Timedelta(days=1))
            assert g.n_train.tolist() == y[g.issue].count().tolist()
            assert g.train_through.tolist() == [
                y[t].last_valid_index() for t in g.issue
            ]
            np.testing.assert_allclose(g.actual, actual.loc[months])
            np.testing.assert_allclose(g["last"], last.loc[months, "last"])
            if k in ("E01", "E02"):
                np.testing.assert_allclose(
                    g.prediction, last.loc[months, "last" if k == "E01" else "seasonal"]
                )
            e = g.actual - g.prediction
            hit = np.sign(g.actual - g["last"]) == np.sign(g.prediction - g["last"])
            np.testing.assert_allclose(e, g.error, atol=1e-10)
            assert hit.equals(g.hit)
            np.testing.assert_allclose(
                [
                    len(e),
                    abs(e).mean(),
                    np.linalg.norm(e) / np.sqrt(len(e)),
                    100 * hit.mean(),
                    e.mean(),
                    e.autocorr(),
                ],
                report.loc[
                    k, ["n", "mae", "rmse", "direction_pct", "bias", "lag1"]
                ].astype(float),
            )
    np.testing.assert_allclose(
        metrics.gain_pct, 100 * (1 - metrics.mae / metrics.at["E01", "mae"])
    )
    calibration = val[val.id == "E08"]
    radius = sorted(abs(calibration.actual - calibration.prediction))[55]
    assert radius == pytest.approx(plan["radius"])
    p = bt[bt.id == "E08"]
    np.testing.assert_allclose(p.lower, p.prediction - radius)
    np.testing.assert_allclose(p.upper, p.prediction + radius)
    assert p.actual.between(p.lower, p.upper).sum() == 41


def test_locked_feature_groups():
    specs = plan["models"]
    history = [
        "last",
        "prior",
        "mean6",
        "sd6",
        "mom1",
        "mom3",
        "seasonal",
        "sin",
        "cos",
    ]
    extra = [f"{key}_{months}m" for key in keys[1:] for months in (1, 3)]
    for i in range(3, 11):
        spec = specs[f"E{i:02}"]
        assert spec["mode"] == "change"
        assert spec["features"] == (history if i % 2 else history + extra)
    ridge = specs["E06"]
    assert specs["S01"] == ridge
    for i, key in enumerate(keys[1:], 1):
        expected = history + [
            field for field in extra if not field.startswith(key + "_")
        ]
        assert specs[f"A{i:02}"] == {**ridge, "features": expected}


def test_reconstructed_ppi_revision_exposure():
    v = vault()
    m = pd.Timestamp("2013-01-01")
    issue = m - pd.Timedelta(days=1)
    before = row(v, m, issue)[0]
    ppi = v["WPU0614"]
    assert ppi.columns.min() > issue
    ppi.loc["2012-11-01", ppi.columns.min()] += 10
    after = row(v, m, issue)[0]
    assert after["last"] == pytest.approx(before["last"] + 10)
    assert after["mean6"] == pytest.approx(before["mean6"] + 10 / 6)
