"""Real data tests require locally acquired and processed snapshot."""

import pandas as pd
import pytest

from chempredict.evaluation import development, load, partition
from chempredict.preprocess import cfg, interim, inventory, processed, target

pytestmark = pytest.mark.skipif(
    not (processed / "labels.parquet").exists(), reason="run features first"
)


def test_availability():
    assert len(inventory()) == 67
    a = pd.read_parquet(processed / "availability.parquet")
    assert (a.observation < a.issue).all()
    assert (a.available_by <= a.issue).all()
    assert (a.publication.isna() | (a.publication <= a.issue)).all()
    test = a[a.month >= cfg["test"][0]]
    assert not test.reconstructed.any() and (test.vintage <= test.issue).all()
    assert not a.duplicated(["month", "series"]).any()
    assert a[
        (a.issue == "2025-12-31") & (a.series == target)
    ].observation.item() == pd.Timestamp("2025-09-01")


def test_training_labels():
    x, y = load()
    v = pd.read_parquet(interim / f"{target}.parquet")
    for m in x.loc[cfg["validation"][0] :].index:
        train, known, one = partition(x, y, m)
        date = one.issue.item()
        assert (train.issue < date).all()
        pd.testing.assert_series_equal(
            known, v.loc[known.index, date], check_names=False
        )


def test_selection_isolation(monkeypatch):
    x, y = load()
    import chempredict.evaluation as ev

    def spy(a, b, months, spec):
        assert a.index.max() <= pd.Timestamp(cfg["validation"][1])
        assert b.columns.max() == pd.Timestamp(cfg["selection_asof"])
        assert months.max() < pd.Timestamp(cfg["test"][0])
        return pd.DataFrame({"prediction": range(len(months)), "last": 1}, index=months)

    monkeypatch.setattr(ev, "walk", spy)
    assert len(development(x, y)[0]) == 10


def test_latest():
    x, _ = load()
    market = pd.read_parquet(interim / "market.parquet")
    assert x.iloc[-1]["last"] == market[target].dropna().iloc[-1]
    assert x.iloc[-1].issue == pd.Timestamp(cfg["preview_issue"])
