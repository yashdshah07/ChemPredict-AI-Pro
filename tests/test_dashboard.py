"""Use the real local tables and exercise every view with Streamlit."""

from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest


@pytest.mark.skipif(
    not Path("artifacts/shap.csv").exists(), reason="run pipeline first"
)
def test_navigation_and_export():
    app = AppTest.from_file(Path("app.py").resolve(), default_timeout=10).run()
    assert len(app.button) == 6
    for i in range(6):
        app.button[i].click().run()
        assert not app.exception
        if i < 5:
            assert len(app.get("plotly_chart")) >= 1
        if i in (2, 3):
            assert len(app.get("download_button")) >= 1


@pytest.mark.parametrize("partial", [False, True])
def test_incomplete_study(tmp_path, monkeypatch, partial):
    from chempredict import dashboard

    monkeypatch.setattr(dashboard, "A", tmp_path)
    if partial:
        (tmp_path / "shap.csv").write_text("id,feature\n")
        (tmp_path / "preview.csv").touch()
    app = AppTest.from_file(Path("app.py").resolve()).run()
    assert not app.exception and not app.button
    assert "metrics.csv" in app.info[0].value
