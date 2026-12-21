"""Tiny synthetic regression dataset. Only used for testing, never for analytics outputs."""

import hashlib
from datetime import UTC, datetime, timedelta

import duckdb
import pandas as pd

from adopt.pipeline import run


def test_order_mode_censor_and_dedup(tmp_path):
    raw = tmp_path / "raw"
    raw.mkdir()
    start = datetime(2018, 7, 2, 12, tzinfo=UTC)
    records = []

    def put(uid, name, h):
        records.append((uid, name, start + timedelta(hours=h), start, 1.0))

    put("bounds", "screen_view", -36)
    put("bounds", "screen_view", 24 * 11)
    for uid in ("a", "b", "c"):
        put(uid, "first_open", 0)
    put("a", "level_start", 0.1)
    put("a", "level_complete", 0.2)
    put("a", "level_complete", 0.2)
    put("a", "level_start", 0.3)
    put("a", "level_start", 24 * 7)
    put("b", "level_start", 0.1)
    put("b", "level_complete_quickplay", 0.2)
    put("c", "level_start", 0.1)
    put("c", "level_complete", 0.1)
    put("last", "first_open", 24 * 9)
    df = pd.DataFrame(records, columns=["user_id", "event_name", "event_ts", "first_touch", "level"])
    df.to_parquet(raw / "fixture.parquet", index=False)
    users = df.groupby("user_id").size().rename("events").reset_index()
    users["user_id"] = users.user_id.map(lambda s: hashlib.md5(s.encode()).hexdigest()[:16])
    users.assign(platform="IOS", traffic_source="fixture", country="Test").to_csv(
        raw / "10_users.csv", index=False
    )
    pd.DataFrame(
        {
            "user_pseudo_id": ["a"],
            "app_version": ["fixture"],
            "device_category": ["mobile"],
            "platform": ["IOS"],
        }
    ).to_csv(raw / "first_open_versions.csv", index=False)
    run(raw, tmp_path / "build", tmp_path / "out", verify=False)
    with duckdb.connect(str(tmp_path / "build/adopt.duckdb"), read_only=True) as con:
        assert con.sql("select user_id from fact_adoption where won is not null").fetchall() == [("a",)]
        assert (
            con.sql("select count(*) from fact_retention where user_id='last' and day_n=7").fetchone()[0] == 0
        )
        assert (
            con.sql(
                "select count(*) from stg_game where user_id='a' and event_name='level_complete'"
            ).fetchone()[0]
            == 1
        )
        assert con.sql("select count(*) from fact_retention where day_n=7 and retained").fetchone()[0] == 1
