with bounds as (
    select min(cast(event_ts as date)) + 1 as first_full_day,
           max(cast(event_ts as date)) - 1 as last_full_day
    from {{ source('bronze','raw_events') }}
), opens as (
    select user_id, min(event_ts) as opened
    from {{ source('bronze','raw_events') }}
    where event_name = 'first_open' and user_id is not null
    group by user_id
)
select o.*, cast(opened as date) as cohort_day, date_trunc('week', opened)::date as cohort_week,
       b.last_full_day, coalesce(u.platform, 'Unknown') as platform,
       coalesce(nullif(trim(u.traffic_source),''),'Unknown') as channel, u.country
from opens o cross join bounds b
left join {{ source('bronze','raw_users') }} u
    on lower(u.user_id)=substr(md5(o.user_id),1,16)
where cast(opened as date) between b.first_full_day and b.last_full_day
