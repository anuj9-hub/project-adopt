select a.cohort_week,a.platform,coalesce(v.app_version,'Unknown') as app_version,
       coalesce(v.device_category,'Unknown') as device_category,count(*) as users,
       count(a.won) as won,countif(a.exceptions>0) as exception_users,count(r.user_id) as eligible_d7,
       countif(r.retained) as returned_d7
from {{ ref('fact_adoption') }} a left join {{ source('bronze','raw_versions') }} v
on a.user_id=v.user_pseudo_id and a.platform=v.platform
left join {{ ref('fact_retention') }} r on a.user_id=r.user_id and r.day_n=7
group by all
