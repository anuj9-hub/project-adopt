"""Build a local database and publish aggregate outputs only after passing dbt tests."""

import argparse
import json
import logging
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import duckdb

from .inputs import BUILD, CONFIG, RAW, ROOT, acquire, digest

MARTS = (
    "mart_funnel",
    "mart_retention",
    "mart_segments",
    "mart_weekly",
    "mart_friction",
    "mart_paths",
    "mart_features",
    "mart_release",
)


def run(raw=RAW, build=BUILD, output=None, *, verify=True):
    raw, build = Path(raw), Path(build)
    output = Path(output) if output else ROOT / "data/aggregates"
    build.mkdir(parents=True, exist_ok=True)
    if verify:
        for name, checksum in CONFIG["hashes"].items():
            if not (raw / name).is_file() or digest(raw / name) != checksum:
                raise ValueError(f"Missing or changed input {name}. Run python -m adopt.pipeline --fetch.")
    with tempfile.TemporaryDirectory(dir=build) as tempdir:
        temp = Path(tempdir)
        db = temp / "adopt.duckdb"
        with duckdb.connect(str(db)) as con:
            con.execute("set timezone='UTC'")
            con.execute("set threads=2")
            con.read_parquet(str(raw / "*.parquet")).create("raw_events")
            con.read_csv(str(raw / "10_users.csv"), all_varchar=True).create("raw_users")
            con.read_csv(str(raw / "first_open_versions.csv"), all_varchar=True).project(
                "user_pseudo_id, app_version, device_category, platform"
            ).create("raw_versions")
            if con.sql("select count(*)-count(distinct user_pseudo_id) from raw_versions").fetchone()[0]:
                raise ValueError("Duplicate first-open version key.")
            mismatches = con.sql("""
                with counts as (select substr(md5(user_id),1,16) k,count(*) n from raw_events group by 1)
                select count(*) from counts e full join raw_users u on e.k=lower(u.user_id)
                where e.k is null or u.user_id is null or e.n<>cast(u.events as bigint)
            """).fetchone()[0]
            if mismatches or con.sql("select count(*)-count(distinct user_id) from raw_users").fetchone()[0]:
                raise ValueError("The metadata join failed one-to-one event count reconciliation.")
        env = {**os.environ, "ADOPT_DB": str(db.resolve()), "DBT_SEND_ANONYMOUS_USAGE_STATS": "false"}
        command = shutil.which(
            "dbt", path=str(Path(sys.executable).parent) + os.pathsep + os.environ.get("PATH", "")
        )
        if not command:
            raise RuntimeError("Install project dependencies in the active Python environment.")
        subprocess.run(
            [
                command,
                "build",
                "--project-dir",
                str(ROOT / "dbt_adopt"),
                "--profiles-dir",
                str(ROOT / "dbt_adopt"),
                "--target-path",
                str(temp / "target"),
                "--log-path",
                str(temp / "logs"),
            ],
            check=True,
            env=env,
        )
        exports = temp / "aggregates"
        exports.mkdir()
        with duckdb.connect(str(db), read_only=True) as con:
            con.execute("set timezone='UTC'")
            for mart in MARTS:
                con.table(mart).order("ALL").write_csv(str(exports / f"{mart}.csv"), header=True)
            from .statistics import evidence

            evidence(con).to_csv(exports / "statistics.csv", index=False)
        results = json.loads((temp / "target/run_results.json").read_text())
        (exports / "dbt_checks.json").write_text(
            json.dumps({v["unique_id"]: v["status"] for v in results["results"]}, indent=2)
        )
        db.replace(build / "adopt.duckdb")
        output.mkdir(parents=True, exist_ok=True)
        for item in sorted(exports.iterdir()):
            shutil.copy2(item, output / (item.name + ".new"))
            (output / (item.name + ".new")).replace(output / item.name)
    logging.getLogger(__name__).info("Published verified analytics to %s", output)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--fetch", action="store_true", help="Acquire and verify the historical extracts before building."
    )
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO)
    if args.fetch:
        acquire()
    run()
