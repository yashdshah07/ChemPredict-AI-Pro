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
