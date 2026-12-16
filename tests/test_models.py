"""Synthetic fixtures. Real snapshot assertions in test_integration."""

import numpy as np
import pandas as pd
import pytest

from chempredict.evaluation import metrics, partition, score
from chempredict.features import columns
from chempredict.models import candidates, fit_predict


@pytest.fixture
def sample():
    rng = np.random.default_rng(42)
    x = pd.DataFrame(rng.normal(size=(35, len(columns()))), columns=columns())
    x.loc[4, "last"] = np.nan
    x.loc[34, "prior"] = 99999
    return x.iloc[:-1], x.iloc[:-1].mom1 * 3, x.iloc[-1:]


def test_fitted_statistics(sample):
    x, y, one = sample
    spec = dict(candidates())["E06"][0] | {"mode": "level"}
    _, pipe = fit_predict(spec, x, y, one)
    assert np.allclose(pipe[0].statistics_, x.median())
    assert np.allclose(pipe[1].mean_, x.fillna(x.median()).mean())


@pytest.mark.parametrize("key", dict(candidates()))
def test_families(key, sample):
    x, y, one = sample
    x = x.fillna(0)
    spec = dict(candidates())[key][0]
    value, _ = fit_predict(spec, x, y, one)
    assert np.isfinite(value) and value == fit_predict(spec, x, y, one)[0]
    if key == "E01":
        assert value == one["last"].iloc[0]
    if key == "E02":
        assert value == one.seasonal.iloc[0]


def test_unreleased():
    month = pd.Timestamp("2020-03-01")
    issue = pd.Timestamp("2020-02-29")
    x = pd.DataFrame({"issue": [issue]}, index=[month])
    y = pd.DataFrame({issue: [3]}, index=[pd.Timestamp("2020-02-01")])
    with pytest.raises(ValueError):
        partition(x, y, month)


def test_scoring():
    df = pd.DataFrame({"prediction": [2.0, 1.0, 0.0], "last": [1.0, 1.0, 1.0]})
    m = metrics(score(df, pd.Series([4.0, 1.0, 2.0])))
    assert m["mae"] == pytest.approx(4 / 3)
    assert m["rmse"] == pytest.approx((8 / 3) ** 0.5)
    assert m["direction_pct"] == pytest.approx(200 / 3)
