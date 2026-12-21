select a.cohort_week,a.platform,a.channel,a.segment,count(*) as users,
       count(r.user_id) as eligible_d7,countif(r.retained) as retained_d7,
       sum(a.failures) as failures,sum(a.retries) as retries,
       countif(a.won<=a.first_session_end) as first_session_wins,
       countif(a.first_session_end is not null) as observed_sessions
from {{ ref('fact_adoption') }} a left join {{ ref('fact_retention') }} r on a.user_id=r.user_id and r.day_n=7
group by all
