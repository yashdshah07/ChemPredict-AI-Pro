"""Monthly observations with explicit vintage boundaries."""

import io
import json
import tarfile
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

from . import vintages
from .ingest import collect, digest, raw, sources, verify

cfg = yaml.safe_load(Path("experiment.yaml").read_text())
target = cfg["target"]
externals = list(sources)[1:]
interim = Path("data/interim")
processed = Path("data/processed")
out = Path("artifacts")
reports = Path("reports")
for folder in [interim, processed, out, reports]:
    folder.mkdir(parents=True, exist_ok=True)


def acquire():
    if (
        cfg["snapshot"] == "20261216"
        and not (raw / cfg["snapshot"] / "manifest.json").exists()
    ):
        from .restore import restore

        restore()
        return
    collect(cfg["snapshot"])
    vintages.collect()


def inventory():
    folder = raw / cfg["snapshot"]
    files = {v["file"]: v for v in verify(folder).values()}
    for name, url in vintages.urls():
        f = raw / "vintages" / name
        meta = json.loads(Path(str(f) + ".json").read_text())
        if meta["url"] not in (url, vintages.pin(url)) or digest(f) != meta["sha256"]:
            raise ValueError(name)
        files[name] = meta
    hashes = {name: row["sha256"] for name, row in files.items()}
    lock = Path("snapshot.json")
    (interim / "inventory.json").write_text(json.dumps(files, indent=2))
    if lock.exists() and json.loads(lock.read_text()) != hashes:
        raise ValueError(
            "Sources changed. Restore frozen raw files or version a new study."
        )
    return hashes


def validate(x, key):
    x = x.copy()
    x.index = pd.to_datetime(x.index, errors="raise")
    if x.index.hasnans or x.index.has_duplicates or not x.index.is_monotonic_increasing:
        raise ValueError("Invalid observation dates")
    if sources[key][-1] == "monthly":
        if not x.index.is_month_start.all():
            raise ValueError("Expected monthly dates")
    elif x.index.to_series().diff().median() > pd.Timedelta(days=3):
        raise ValueError("Expected daily observations")
    x = pd.to_numeric(x, errors="raise").astype(float)
    if not np.isfinite(x.dropna()).all() or x.count() == 0:
        raise ValueError("Invalid values")
    if key in (target, "DEXINUS") and (x <= 0).any():
        raise ValueError("Invalid unit range")
    return x.rename(key)


def read_gpr(file):
    d = pd.read_stata(file, columns=["month", "GPR"]).dropna(how="all")
    return validate(d.set_index("month").GPR, "GPR").loc["1985":]


def fred(file, key):
    d = pd.read_csv(file, na_values=["."])
    if list(d) != ["observation_date", key]:
        raise ValueError(key)
    return validate(d.set_index("observation_date")[key], key)


def monthly(x, key):
    s = x.resample("MS")
    return s.mean().where(
        s.count() >= (1 if sources[key][-1] == "monthly" else cfg["min_daily"])
    )


def latest():
    folder = raw / cfg["snapshot"]
    details = []
    frames = {}
    prints = []
    for key, r in verify(folder).items():
        f = folder / r["file"]
        x = read_gpr(f) if key == "GPR" else fred(f, key)
        m = monthly(x, key).loc[:"2026-11"]
        frames[key] = m
        name, publisher, unit, frequency = sources[key]
        last = x.last_valid_index()
        prints.append(
            [
                name,
                publisher,
                frequency,
                last.strftime("%b %Y" if frequency == "monthly" else "%d %b %Y"),
                x.loc[last],
                unit,
                r["modified"],
            ]
        )
        details.append(
            [
                key,
                x.first_valid_index().date(),
                x.last_valid_index().date(),
                len(x),
                x.isna().sum(),
                m.loc["2008":].isna().sum(),
                sources[key][2],
            ]
        )
    pd.DataFrame(
        prints,
        columns=[
            "Series",
            "Publisher",
            "Frequency",
            "Observation",
            "Value",
            "Unit",
            "File modified (GMT)",
        ],
    ).to_csv(interim / "prints.csv", index=False)
    q = pd.DataFrame(
        details,
        columns=[
            "Series",
            "First",
            "Last",
            "Raw rows",
            "Nulls",
            "Excluded months since 2008",
            "Units",
        ],
    )
    panel = pd.DataFrame(frames).loc["2007":]
    panel.to_parquet(interim / "market.parquet")
    (reports / "quality.md").write_text(
        "# Latest snapshot quality\n\n"
        + q.to_markdown(index=False)
        + "\n\nRows include vendor calendar blanks. Recent GPR begins in 1985. The market table stops at November 2026 to exclude partial December. Daily series require 15 observations per calendar month. No interpolation. Sparse months since January 2008 follow.\n\n"
        + panel.loc["2008":].isna().loc[lambda x: x.any(axis=1)].to_markdown()
        + "\n"
    )
    return panel


def archive(key):
    series = {}
    for f in sorted((raw / "vintages").glob(f"{key}-*")):
        if f.suffix == ".xz":
            with tarfile.open(f) as tar:
                for member in tar:
                    if member.name.startswith(
                        "data_gpr_export_"
                    ) and member.name.endswith(".dta"):
                        date = (
                            pd.to_datetime(member.name[-10:-4], format="%Y%m")
                            + pd.offsets.MonthEnd()
                        )
                        series[date] = read_gpr(
                            io.BytesIO(tar.extractfile(member).read())
                        )
        if f.suffix == ".csv":
            d = pd.read_csv(f, index_col="observation_date", na_values=["."])
            year = f.stem.split("-")[1]
            expected = pd.date_range(
                year + "-01-01", min(year + "-12-31", "2026-11-30"), freq="ME"
            )
            if list(d) != list(expected.strftime(key + "_%Y%m%d")):
                raise ValueError(f)
            for col, date in zip(d, expected):
                x = validate(d[col], key)
                if x.last_valid_index() > date:
                    raise ValueError("Future observation")
                series[date] = monthly(x, key)
    return pd.DataFrame(series).sort_index(axis=1).loc["2007":]


def prepare():
    inventory()
    current = latest()
    for k in sources:
        x = archive(k).loc[:, :"2026-11"].reindex(current.index)
        x[pd.Timestamp(cfg["preview_issue"])] = current[k]
        x.to_parquet(interim / f"{k}.parquet")
