export OMP_NUM_THREADS=2
export OPENBLAS_NUM_THREADS=2
export VECLIB_MAXIMUM_THREADS=2
export MKL_NUM_THREADS=2
UV := $(if $(wildcard .bootstrap/bin/uv),.bootstrap/bin/uv,uv)
BIN := .venv/bin
.PHONY: setup all collect validate features eda train backtest explain report test dashboard
setup:
	$(UV) sync --locked
all collect validate features eda train backtest explain report:
	$(BIN)/python -m chempredict.pipeline $@
test:
	$(BIN)/ruff check src tests app.py
	$(BIN)/ruff format --check src tests app.py
	$(BIN)/pytest -q
dashboard:
	$(BIN)/streamlit run app.py --server.address localhost --server.headless true
.PHONY: restore
restore:
	$(BIN)/python -m chempredict.restore
.PHONY: verify
verify:
	shasum -a 256 -c reports/replay.sha256
