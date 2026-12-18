"""Batch ALFRED month-end vintages and the authors' annual GPR archives."""

import json
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime

import pandas as pd
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from .ingest import digest, raw, sources


def pin(url):
    return url.replace("/master/", "/6049d8c6c5f5e86d4b7605209e72fc9371d28a9d/")


def urls():
    for year in range(2021, 2027):
        yield (
            f"GPR-{year}.tar.xz",
            f"https://raw.githubusercontent.com/iacoviel/iacoviel.github.io/master/gpr_archive_files/gpr_vintages_{year}.tar.xz",
        )
    for key in list(sources)[:-1]:
        for year in range(2016, 2027):
            days = pd.date_range(
                f"{year}-01-01", min(f"{year}-12-31", "2026-11-30"), freq="ME"
            )
            ids = ",".join([key] * len(days))
            dates = ",".join(days.strftime("%Y-%m-%d"))
            yield (
                f"{key}-{year}.csv",
                f"https://alfred.stlouisfed.org/graph/alfredgraph.csv?id={ids}&vintage_date={dates}",
            )


def fetch(pair):
    name, url = pair
    file = raw / "vintages" / name
    meta = file.with_suffix(file.suffix + ".json")
    if not meta.exists():
        s = requests.Session()
        s.mount(
            "https://",
            HTTPAdapter(
                max_retries=Retry(
                    total=3, backoff_factor=2, status_forcelist=[429, 502, 503, 504]
                )
            ),
        )
        url = pin(url)
        r = s.get(url, timeout=80)
        if not r.ok or not r.content.startswith(
            b"observation_date," if name.endswith(".csv") else b"\xfd7zXZ"
        ):
            print(name, r.status_code, r.content[:48], flush=True)
            return False
        with file.open("xb") as f:
            f.write(r.content)
        file.chmod(0o444)
        meta.write_text(
            json.dumps(
                {
                    "url": url,
                    "retrieved": datetime.now(UTC).isoformat(),
                    "sha256": digest(file),
                },
                indent=2,
            )
        )
        print(name, len(r.content), flush=True)
    rec = json.loads(meta.read_text())
    if digest(file) != rec["sha256"] or rec["url"] not in (url, pin(url)):
        raise ValueError(name)
    return True


def collect():
    (raw / "vintages").mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(2) as pool:
        if not all(list(pool.map(fetch, urls()))):
            raise ValueError("Missing vintages")


if __name__ == "__main__":
    collect()
