"""Forecast and audit additive explanations in index points."""

import joblib
import numpy as np
import pandas as pd
import shap
from threadpoolctl import threadpool_limits

from .evaluation import load, locked, partition
from .models import fit_predict
from .preprocess import out


def contributions(model, spec, train, one):
    cols = spec["features"]
    est = model[-1]
    z = model[:-1].transform(one[cols])
    if spec["family"] in ("linear", "ridge"):
        bg = model[:-1].transform(train[cols])
        explainer = shap.LinearExplainer(
            est, shap.maskers.Independent(bg, max_samples=len(bg))
        )
    else:
        explainer = shap.TreeExplainer(est, feature_perturbation="tree_path_dependent")
    explanation = explainer(z)
    base = float(np.asarray(explanation.base_values).ravel()[0])
    offset = float(one["last"].iloc[0]) if spec["mode"] == "change" else 0.0
    return base + offset, explanation.values[0]


@threadpool_limits.wrap(limits=2)
def explain():
    plan = locked()
    x, y = load()
    train, known, one = partition(x, y, x.index[-1])
    records = []
    preview = []
    for key in dict.fromkeys([plan["winner"], "E06", "E10"]):
        spec = plan["models"][key]
        pred, model = fit_predict(spec, train, known, one)
        preview.append(
            {
                "id": key,
                "issue": one.issue.item(),
                "month": one.index[0],
                "last": one["last"].item(),
                "prediction": pred,
            }
        )
        if model is None:
            continue
        joblib.dump(model, out / f"{key}.joblib")
        base, phi = contributions(model, spec, train, one)
        if not np.isclose(base + phi.sum(), pred, atol=0.001, rtol=0):
            raise ValueError("Local additivity")
        # Use historical training feature rows for global summaries, never future inputs.
        _, matrix = global_values(model, spec, train)
        for col, local, importance in zip(
            spec["features"], phi, abs(matrix).mean(axis=0), strict=True
        ):
            records.append(
                {
                    "id": key,
                    "feature": col,
                    "contribution": local,
                    "importance": importance,
                    "base": base,
                    "input": one[col].item(),
                    "prediction": pred,
                }
            )
    pd.DataFrame(preview).to_csv(out / "preview.csv", index=False)
    pd.DataFrame(records).to_csv(out / "shap.csv", index=False)


def global_values(model, spec, train):
    z = model[:-1].transform(train[spec["features"]])
    if spec["family"] in ("linear", "ridge"):
        e = shap.LinearExplainer(
            model[-1], shap.maskers.Independent(z, max_samples=len(z))
        )
    else:
        e = shap.TreeExplainer(model[-1], feature_perturbation="tree_path_dependent")
    values = e(z)
    if not np.allclose(
        values.base_values + values.values.sum(axis=1),
        model[-1].predict(z),
        atol=0.001,
        rtol=0,
    ):
        raise ValueError("Global additivity")
    return values.base_values, values.values
