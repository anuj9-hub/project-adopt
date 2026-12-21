select c.user_id,c.cohort_day,c.cohort_week,c.platform,c.channel,k.day_n,
       exists(select 1 from {{ ref('int_daily_play') }} a where a.user_id=c.user_id
               and a.day=c.cohort_day+k.day_n) as retained,
       exists(select 1 from {{ ref('int_daily_play') }} a where a.user_id=c.user_id
               and a.day between c.cohort_day+k.day_n and c.last_full_day) as rolling_retained
from {{ ref('int_cohort') }} c cross join (values (1),(3),(7),(14),(30)) k(day_n)
where c.cohort_day+k.day_n <= c.last_full_day
