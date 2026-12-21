select r.user_id from {{ ref('fact_retention') }} r left join {{ ref('int_cohort') }} c using(user_id)
where c.user_id is null or r.cohort_day+r.day_n>c.last_full_day or (r.retained and not r.rolling_retained)
union all
select user_id from {{ ref('fact_retention') }} group by user_id,day_n having count(*)>1
