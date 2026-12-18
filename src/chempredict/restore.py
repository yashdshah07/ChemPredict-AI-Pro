"""Recover the frozen snapshot from dated sources. Preserve original response bytes."""

import json
from datetime import UTC, datetime
from hashlib import sha256
from pathlib import Path

import pandas as pd
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from .ingest import digest, raw, sources, verify
from .vintages import collect, pin


def response(name, url):
    dest = raw / "recovery" / name
    dest.parent.mkdir(parents=True, exist_ok=True)
    meta = dest.with_suffix(".json")
    if not dest.exists():
        with requests.Session() as session:
            session.mount(
                "https://",
                HTTPAdapter(
                    max_retries=Retry(
                        total=3, backoff_factor=1, status_forcelist=[429, 502, 503, 504]
                    )
                ),
            )
            r = session.get(url, timeout=90)
            r.raise_for_status()
        with dest.open("xb") as f:
            f.write(r.content)
        dest.chmod(0o444)
        meta.write_text(
            json.dumps(
                {
                    "url": url,
                    "sha256": digest(dest),
                    "retrieved": datetime.now(UTC).isoformat(),
                },
                indent=2,
            )
        )
    info = json.loads(meta.read_text())
    if digest(dest) != info["sha256"] or info["url"] != url:
        raise ValueError(name)
    return dest, info


def normalize(key, file):
    if key == "GPR":
        return file.read_bytes()
    x = pd.read_csv(file)
    if list(x) != ["observation_date", key + "_20261216"]:
        raise ValueError("Wrong vintage")
    x.columns = ["observation_date", key]
    precision = {"WPU0614": 3, "DEXINUS": 4}.get(key, 2)
    return x.to_csv(
        index=False, float_format=f"%.{precision}f", lineterminator="\n"
    ).encode()


def restore():
    lock = json.loads(Path("snapshot.json").read_text())
    original = json.loads(Path("retrieval.json").read_text())
    folder = raw / "20261216"
    folder.mkdir(parents=True, exist_ok=True)
    manifest = folder / "manifest.json"
    if not manifest.exists():
        records = {}
        for key in sources:
            name = key + (".dta" if key == "GPR" else ".csv")
            url = (
                f"https://alfred.stlouisfed.org/graph/alfredgraph.csv?id={key}&vintage_date=2026-12-16"
                if key != "GPR"
                else pin(
                    "https://raw.githubusercontent.com/iacoviel/iacoviel.github.io/master/gpr_files/data_gpr_export.dta"
                )
            )
            file, info = response(name, url)
            data = normalize(key, file)
            if sha256(data).hexdigest() != lock[name]:
                raise ValueError(f"Archive changed for {key}")
            dest = folder / name
            if dest.exists():
                if digest(dest) != lock[name]:
                    raise ValueError(f"Conflicting file {name}. Use a fresh directory.")
            else:
                with dest.open("xb") as f:
                    f.write(data)
                dest.chmod(0o444)
            records[key] = {**original[name], "recovered_from": info}
        with manifest.open("x") as f:
            json.dump(records, f, indent=2)
        manifest.chmod(0o444)
    verify(folder)
    collect()


if __name__ == "__main__":
    restore()
