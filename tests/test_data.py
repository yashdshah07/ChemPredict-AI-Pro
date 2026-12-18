"""Synthetic data only."""

from io import StringIO

import pandas as pd
import pytest

from chempredict.features import inputs, row
from chempredict.preprocess import fred, monthly, target, validate


def test_parser():
    x = fred(StringIO("observation_date,WPU0614\n2000-01-01,4\n2000-02-01,.\n"), target)
    assert x.iloc[0] == 4 and pd.isna(x.iloc[1])


@pytest.mark.parametrize(
    "content",
    [
        "wrong,columns\na,b",
        "observation_date,WPU0614\n2020-01-01,bad",
        "observation_date,WPU0614\n2020-01-01,4\n2020-01-01,5",
        "observation_date,WPU0614\n2020-01-02,5",
        "observation_date,WPU0614\nbad,1",
    ],
)
def test_schema(content):
    with pytest.raises(ValueError):
        fred(StringIO(content), target)


def test_daily():
    s = pd.Series(range(44), index=pd.date_range("2020-01-01", periods=44))
    a = monthly(validate(s, "DHHNGSP"), "DHHNGSP")
    assert a.iloc[0] == 15 and pd.isna(a.iloc[1])


def panel():
    dates = pd.date_range("2018-01-01", periods=48, freq="MS")
    return pd.DataFrame(
        {
            pd.Timestamp("2020-01-31"): range(1, 49),
            pd.Timestamp("2020-02-29"): range(2, 50),
        },
        index=dates,
        dtype=float,
    )


def test_future_and_rolling():
    v = panel()
    issue = v.columns[0]
    month = pd.Timestamp("2020-02-01")
    x, a = row({target: v}, month, issue)
    assert x["last"] == 24 and x["mean6"] == 21.5 and x["seasonal"] == 14
    v.loc["2020":] = 999
    v.iloc[:, 1] = 777
    assert x == row({target: v}, month, issue)[0]
    assert a[0]["available_by"] <= issue


def test_release_delay():
    v = panel()
    v.loc["2019-12-01", :] = float("nan")
    assert inputs(v, v.columns[0], target)[1]["value"] == 23
    with pytest.raises(ValueError):
        row({target: v}, v.index[0], v.columns[0])


def test_publication_guard(monkeypatch):
    from chempredict.features import published

    v = panel()
    monkeypatch.setitem(published, "2019-12", "2020-02-05")
    with pytest.raises(ValueError):
        inputs(v, v.columns[0], target)


def test_recovery_format(tmp_path):
    from chempredict.restore import normalize

    file = tmp_path / "simulated.csv"
    file.write_text("observation_date,WPU0614_20261216\n2020-01-01,1.2\n")
    assert normalize(target, file) == b"observation_date,WPU0614\n2020-01-01,1.200\n"
    with pytest.raises(ValueError):
        normalize("DEXINUS", file)


def test_future_external_values():
    v = panel()
    issue = v.columns[0]
    m = pd.Timestamp("2020-02-01")
    a = row({"DHHNGSP": v}, m, issue)[0]
    v.loc["2020":, :] = 5555
    assert row({"DHHNGSP": v}, m, issue)[0] == a
