"""Aggregated evidence tables for management reporting and independent controls."""

import json
from pathlib import Path

import duckdb

from .inputs import BUILD, RAW, ROOT

QUERIES = {
    "event_taxonomy": """select event_name,count(*) as events,count(distinct user_id) as users,
  count(level) as rows_with_level,case when event_name='first_open' or event_name='firebase_campaign' then 'Acquisition'
  when starts_with(event_name,'level_start') then 'Core start' when starts_with(event_name,'level_complete') then 'Success'
  when starts_with(event_name,'level_fail') then 'Failure' when starts_with(event_name,'level_') then 'Progression'
  when event_name in ('app_exception','error','app_update','os_update','app_clear_data','app_remove') then 'Technical'
  when event_name in ('session_start','screen_view','user_engagement') then 'Lifecycle'
  when event_name in ('in_app_purchase','ad_reward','spend_virtual_currency') then 'Economy'
  when event_name in ('use_extra_steps','challenge_a_friend','challenge_accepted','select_content') then 'Feature'
  else 'Other' end as category from raw_events group by all order by events desc""",
    "baseline": """select (select count(*) from raw_events) as events,(select count(distinct user_id) from raw_events) as users,
  (select count(distinct event_name) from raw_events) as event_types,(select min(event_ts) from raw_events) as first_utc,
  (select max(event_ts) from raw_events) as last_utc,(select count(distinct event_ts::date) from raw_events) as utc_dates,
  (select count(distinct user_id) from raw_events where event_name='first_open') as all_openers,
  (select count(*) from int_cohort) as full_day_openers,(select count(*) from fact_adoption) as eligible_24h,
  (select count(*) from raw_events where user_id is null or trim(user_id) in ('','<Other>')) as missing_ids,
  (select count(*) from raw_events where event_ts is null) as missing_times,
  (select count(*) from raw_events where first_touch>event_ts) as first_touch_after_event,
  (select sum(n-1) from (select count(*) n from raw_events group by user_id,event_ts,event_name,level having count(*)>1)) as duplicate_like_rows,
  (select count(*) from fact_adoption where first_session_end is null) as missing_first_sessions,
  (select count(*) from raw_versions) as version_keys,
  (select count(*) from int_sessions) as inferred_visits,
  (select count(*) from fact_adoption a where exists(select 1 from raw_events e where e.user_id=a.user_id and e.event_ts<a.opened)) as openers_with_prior_event""",
    "rollup_funnel": """select hours,sum(opened)::int as opened,sum(started)::int as started,sum(won)::int as won,
  sum(repeated)::int as repeated from mart_funnel group by 1 order by 1""",
    "rollup_retention": """select day_n,sum(eligible)::int as eligible,sum(returned)::int as returned,
  sum(returned)/sum(eligible) as rate,sum(rolling_returned)/sum(eligible) as rolling from mart_retention group by 1 order by 1""",
    "rollup_segments": """select segment,sum(users)::int as users,sum(eligible_d7)::int as eligible,sum(retained_d7)::int as returned,
  sum(retained_d7)/nullif(sum(eligible_d7),0) as d7 from mart_segments group by 1 order by users desc""",
    "rollup_levels": """with b as (select level,sum(starters)::int as starters,sum(no_win)::int as without_win,
 sum(repeated_failures)::int as repeat_failures from mart_friction group by 1)
 select *,without_win::double/starters as gap, sum(without_win) over(order by without_win desc,level rows unbounded preceding)/
 nullif(sum(without_win) over(),0) as cumulative_gap_share from b order by without_win desc,level""",
    "robustness": """select a.cohort_week,a.platform,a.won is not null as won,count(*) as eligible,countif(r.retained) as returned
 from fact_adoption a join fact_retention r on a.user_id=r.user_id and r.day_n=7 group by all order by all""",
    "ttv": """select platform,count(*) as eligible,count(won) as completed,
 quantile_cont(date_diff('second',opened,won)/60.0,[0.25,0.50,0.75])::varchar as minutes_quartiles,
 countif(won<=first_session_end) as first_session_wins from fact_adoption group by rollup(platform)""",
    "channel_check": """select a.platform,a.channel,count(*) as eligible_24h,count(a.won) as wins,
 count(r.user_id) as eligible_d7,countif(r.retained) as d7 from fact_adoption a
 left join fact_retention r on a.user_id=r.user_id and r.day_n=7 group by all order by eligible_24h desc""",
    "release_check": """select platform,app_version,sum(users)::int users,sum(won)::int wins,sum(eligible_d7)::int eligible,
 sum(returned_d7)::int returned,sum(exception_users)::int exception_users from mart_release group by all order by users desc""",
    "play_daily": """select day,count(*) as playing_users,countif(wins>0) as winners from int_daily_play group by day order by day""",
    "first_session": """select count(*) as eligible,count(first_session_end) as inferred_sessions,
 countif(won<=first_session_end) as won_in_session,median(date_diff('second',opened,first_session_end)/60.) as median_open_to_end_minutes from fact_adoption""",
    "monitor": """with s as (select cohort_week,platform,sum(opened) as n,sum(won) as k from mart_funnel where hours=24 group by all),
 p as (select *,sum(k) over w as prior_k,sum(n) over w as prior_n from s window w as
 (partition by platform order by cohort_week range between interval '28 days' preceding and interval '7 days' preceding))
 select *, k/n as rate,prior_k/nullif(prior_n,0) as prior_rate,case when n<100 or coalesce(prior_n,0)<400 then 'Insufficient volume'
 when k/n<prior_k/prior_n-0.05 then 'Review tracking and mix' else 'Within review rule' end as review from p order by all""",
}


def diagnostics(db=None, out=None):
    out = Path(out or ROOT / "data/aggregates")
    with duckdb.connect(str(db or BUILD / "adopt.duckdb"), read_only=True) as con:
        con.execute("set threads=2")
        con.execute("set timezone='UTC'")
        for name, query in QUERIES.items():
            con.sql(query).df().to_csv(out / f"{name}.csv", index=False)
        for path in sorted((ROOT / "sql/analysis").glob("*.sql")):
            con.sql(path.read_text()).df().to_csv(out / (path.stem + ".csv"), index=False)
        checks = con.sql(
            """select a.event_name,count(*) as local_events,max(b.total) as independent_events
          from raw_events a join (select event_name,sum(events) as total from read_csv_auto(?) group by event_name) b
          on a.event_name=b.event_name group by a.event_name order by 1""",
            params=[str(RAW / "01_event_counts.csv")],
        ).df()
        checks.to_csv(out / "event_reconciliation.csv", index=False)
        assert len(checks) == con.sql("select count(distinct event_name) from raw_events").fetchone()[0]
        assert (checks.local_events == checks.independent_events).all()
        from shutil import copyfile

        for name in ["00_table_inventory.csv", "02_event_param_keys.csv"]:
            copyfile(RAW / name, out / name)
        manifest = {p.name: len(p.read_text().splitlines()) - 1 for p in sorted(out.glob("*.csv"))}
        (out / "manifest.json").write_text(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    diagnostics()
