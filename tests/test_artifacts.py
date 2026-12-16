"""Real saved-output consistency and reproducibility."""

import joblib
import numpy as np
import pandas as pd
import pytest

from chempredict.evaluation import load, locked, metrics, partition, walk
from chempredict.preprocess import cfg, out

pytestmark = pytest.mark.skipif(
    not (out / "shap.csv").exists(), reason="run pipeline first"
)


def test_common_dates_and_replay():
    plan = locked()
    x, y = load()
    p = pd.read_csv(out / "backtest.csv", parse_dates=["month"])
    stats = pd.read_csv(out / "metrics.csv", index_col="id")
    dates = pd.date_range(*cfg["test"], freq="MS")
    assert set(p.id) == set(plan["models"])
    for key, g in p.groupby("id"):
        assert g.set_index("month").index.equals(dates)
        assert np.isclose(metrics(g)["mae"], stats.at[key, "mae"])
        assert np.allclose(g.actual - g.prediction, g.error)
    replay = walk(x, y, dates[:2], plan["models"][plan["winner"]])
    assert np.allclose(replay.prediction, p[p.id == plan["winner"]].prediction.head(2))


def test_artifacts():
    plan = locked()
    x, y = load()
    _, _, one = partition(x, y, x.index[-1])
    for key, g in pd.read_csv(out / "shap.csv").groupby("id"):
        spec = plan["models"][key]
        model = joblib.load(out / f"{key}.joblib")
        value = float(model.predict(one[spec["features"]])[0])
        if spec["mode"] == "change":
            value += one["last"].item()
        assert np.isclose(value, g.prediction.iloc[0])
        assert abs(value - g.base.iloc[0] - g.contribution.sum()) < 0.001


def test_band_and_comparison():
    p = pd.read_csv(out / "backtest.csv")
    plan = locked()
    s = p[p.id == plan["winner"]]
    assert np.allclose(s.upper - s.lower, 2 * plan["radius"])
    assert np.allclose(s.actual, p[p.id == "E01"].actual)
