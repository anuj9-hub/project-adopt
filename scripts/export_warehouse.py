"""Ship only aggregate relations. The full row-level warehouse is locally rebuildable."""

from pathlib import Path

import duckdb

root = Path(__file__).resolve().parents[1]
out = root / "data/adopt_aggregates.duckdb"
tmp = out.with_name("adopt_aggregates.staging.duckdb")
if tmp.exists():
    tmp.unlink()
with duckdb.connect(str(tmp)) as con:
    for source in sorted((root / "data/aggregates").glob("*.csv")):
        overrides = {}
        if source.name in ("mart_release.csv", "release_check.csv"):
            overrides = {"app_version": "VARCHAR"}
        con.read_csv(str(source), dtype=overrides or None).create(source.stem)
    assert con.sql("select sum(won) from mart_funnel where hours=24").fetchone()[0] == 2374
    assert con.sql("select sum(returned) from mart_retention where day_n=7").fetchone()[0] == 199
tmp.replace(out)
