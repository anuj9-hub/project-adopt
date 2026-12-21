"""Acquire two published extracts of the same source. Only read data files."""

import hashlib
import json
import shutil
import tempfile
import time
import zipfile
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data/raw"
BUILD = ROOT / "data/build"
CONFIG = json.loads((ROOT / "config.json").read_text())


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def transfer(url, target):
    for attempt in range(3):
        try:
            with urlopen(url, timeout=90) as response, target.open("wb") as out:
                shutil.copyfileobj(response, out)
            return
        except OSError:
            if attempt == 2:
                raise
            time.sleep(2**attempt)


def acquire():
    RAW.mkdir(parents=True, exist_ok=True)
    expected = CONFIG["hashes"]
    missing = {n for n, h in expected.items() if not (RAW / n).exists() or digest(RAW / n) != h}
    if not missing:
        return
    with tempfile.TemporaryDirectory(dir=RAW) as tmp:
        stage = Path(tmp)
        if any(n.endswith(".parquet") for n in missing):
            transfer(CONFIG["archive_url"], stage / "source.zip")
            with zipfile.ZipFile(stage / "source.zip") as archive:
                for name in sorted(missing):
                    if name.endswith(".parquet"):
                        with archive.open(name) as src, (stage / name).open("wb") as out:
                            shutil.copyfileobj(src, out)
        for name in sorted(missing):
            if name.endswith(".csv"):
                url = (
                    CONFIG["release_url"] if name == "first_open_versions.csv" else CONFIG["cache_url"] + name
                )
                transfer(url, stage / name)
            if digest(stage / name) != expected[name]:
                raise ValueError(f"Source contents changed: {name}. Review provenance before proceeding.")
        for name in sorted(missing):
            (stage / name).replace(RAW / name)
