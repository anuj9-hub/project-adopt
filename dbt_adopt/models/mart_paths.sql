-- Tied signals stay unordered within a bundle. Restrict to first five distinct gameplay moments.
with moments as (
 select c.user_id,c.cohort_week,c.platform,g.event_ts,
 string_agg(distinct g.event_name,' + ' order by g.event_name) as action
 from {{ ref('fact_adoption') }} c join {{ ref('stg_game') }} g on c.user_id=g.user_id
 and g.event_ts>c.opened and g.event_ts<c.opened+interval '24 hours' group by all
), ordered as (
 select *,row_number() over(partition by user_id order by event_ts) as step,
 lead(action) over(partition by user_id order by event_ts) as next_action from moments
)
select cohort_week,platform,step,action,coalesce(next_action,'End of observed window') as next_action,
 count(*) as users from ordered where step<=5 group by all
