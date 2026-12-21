-- Each player appears once per level. Exclude censored exposure windows.
with exposure as (
 select c.user_id,c.cohort_week,c.platform,g.level,c.opened,
    min(g.event_ts) filter(where g.event_name='level_start') as started
 from {{ ref('fact_adoption') }} c join {{ ref('stg_game') }} g on c.user_id=g.user_id
 and g.event_ts>c.opened and g.event_ts<c.opened+interval '24 hours'
 where g.level is not null group by all
), outcomes as (
 select x.*, min(g.event_ts) filter(where g.event_name='level_complete') as won,
    count(*) filter(where g.event_name='level_fail') as fails
 from exposure x left join {{ ref('stg_game') }} g on x.user_id=g.user_id and x.level=g.level
 and g.event_ts>x.started and g.event_ts<x.opened+interval '24 hours'
 where x.started is not null group by all
)
select cohort_week,platform,level,count(*) as starters,countif(won is null) as no_win,
       countif(fails>=2) as repeated_failures
from outcomes group by all
