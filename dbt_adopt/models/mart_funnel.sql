select c.cohort_week,c.platform,c.channel,f.hours,count(*) as opened,count(f.started) as started,
       count(f.won) as won,count(f.repeated) as repeated,
       median(date_diff('second',c.opened,f.won)/60.0) as median_minutes_to_win
from {{ ref('int_funnel') }} f join {{ ref('int_cohort') }} c using(user_id)
group by all
