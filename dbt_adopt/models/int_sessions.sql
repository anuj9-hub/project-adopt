-- Inactivity-based visits; foreground interaction signals only, 30-minute boundary.
with moments as (
    select user_id,event_ts from {{ source('bronze','raw_events') }}
    where user_id is not null and (event_name in ('first_open','screen_view','user_engagement','session_start','select_content') or starts_with(event_name,'level_'))
    group by all
), ordered as (
    select *,lag(event_ts) over(partition by user_id order by event_ts) as previous from moments
), numbered as (
    select *,sum(case when previous is null or event_ts-previous >= interval '30 minutes' then 1 else 0 end)
        over(partition by user_id order by event_ts) as session_no from ordered
)
select user_id,session_no,min(event_ts) as started,max(event_ts) as ended,count(*) as moments
from numbered group by all
