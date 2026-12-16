"""Write-once local snapshots. Run from the repository root."""

import json
from datetime import UTC, datetime
from hashlib import sha256
from pathlib import Path

import requests
import yaml
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

sources = yaml.safe_load(Path("sources.yaml").read_text())
raw = Path("data/raw")


def url(key):
    if key == "GPR":
        return "https://www.matteoiacoviello.com/gpr_files/data_gpr_export.dta"
    return f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={key}"


def digest(p):
    return sha256(p.read_bytes()).hexdigest()


def verify(folder):
    manifest = json.loads((folder / "manifest.json").read_text())
    if set(manifest) != set(sources):
        raise ValueError("Incomplete snapshot")
    for key, row in manifest.items():
        if digest(folder / row["file"]) != row["sha256"] or row["url"] != url(key):
            raise ValueError(f"Bad provenance for {key}")
    return manifest


def collect(snapshot):
    folder = raw / snapshot
    if (folder / "manifest.json").exists():
        return verify(folder)
    folder.mkdir(parents=True, exist_ok=True)
    s = requests.Session()
    s.mount(
        "https://",
        HTTPAdapter(
            max_retries=Retry(
                total=3, backoff_factor=1, status_forcelist=[429, 500, 502, 503, 504]
            )
        ),
    )
    rows = {}
    for key in sources:
        meta = folder / f"{key}.json"
        if not meta.exists():
            print("Fetching", key, flush=True)
            r = s.get(url(key), timeout=45)
            r.raise_for_status()
            if not r.content or b"<html" in r.content[:512].lower():
                raise ValueError(key)
            path = folder / (key + (".dta" if key == "GPR" else ".csv"))
            with path.open("xb") as f:
                f.write(r.content)
            row = {
                "file": path.name,
                "url": url(key),
                "retrieved": datetime.now(UTC).isoformat(),
                "modified": r.headers.get("last-modified"),
                "sha256": digest(path),
            }
            meta.write_text(json.dumps(row, indent=2))
            path.chmod(0o444)
        rows[key] = json.loads(meta.read_text())
    path = folder / "manifest.json"
    with path.open("x") as f:
        json.dump(rows, f, indent=2)
    path.chmod(0o444)
    return verify(folder)
