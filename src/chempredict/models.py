"""Small CPU estimators. Fit transformations anew at each origin."""

import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from xgboost import XGBRegressor

from .features import columns
from .preprocess import cfg, externals


def candidates():
    yield "E01", [{"family": "persistence"}]
    yield "E02", [{"family": "seasonal"}]
    for i, (name, grid) in enumerate(cfg["search"].items()):
        for ext in [0, 1]:
            yield (
                f"E{3 + 2 * i + ext:02}",
                [
                    {
                        "family": name,
                        "mode": mode,
                        "params": p,
                        "features": columns(externals if ext else []),
                    }
                    for mode in ["change", "level"]
                    for p in grid
                ],
            )


def factory(spec):
    name = spec["family"]
    p = spec["params"]
    seed = cfg["seed"]
    match name:
        case "linear":
            model = LinearRegression()
        case "ridge":
            model = Ridge(**p)
        case "forest":
            model = RandomForestRegressor(
                n_estimators=64, min_samples_leaf=4, random_state=seed, n_jobs=1, **p
            )
        case "xgb":
            model = XGBRegressor(
                n_estimators=60,
                learning_rate=0.05,
                tree_method="hist",
                random_state=seed,
                n_jobs=cfg["threads"],
                **p,
            )
        case _:
            raise ValueError(name)
    steps = [SimpleImputer(strategy="median", keep_empty_features=True)]
    if name in ("linear", "ridge"):
        steps.append(StandardScaler())
    return make_pipeline(*steps, model)


def fit_predict(spec, train, y, one):
    name = spec["family"]
    if name in ("persistence", "seasonal"):
        key = "last" if name == "persistence" else name
        return float(one[key].iloc[0]), None
    cols = spec["features"]
    change = spec["mode"] == "change"
    fitted = factory(spec).fit(train[cols], y - train["last"] if change else y)
    prediction = float(fitted.predict(one[cols])[0])
    if change:
        prediction += float(one["last"].iloc[0])
    if not np.isfinite(prediction):
        raise ValueError("Nonfinite prediction")
    return prediction, fitted
