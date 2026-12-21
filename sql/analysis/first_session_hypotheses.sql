with e as (
 select a.user_id,a.opened,a.won,a.started,r.retained,
 count(*) filter(where starts_with(g.event_name,'level_fail')) as session_fails
 from fact_adoption a join fact_retention r on a.user_id=r.user_id and r.day_n=7
 left join stg_game g on g.user_id=a.user_id and g.event_ts>=a.opened
 and g.event_ts<=a.first_session_end and g.event_ts<a.opened+interval '24 hours'
 group by all
), labels as (
 select 'H01 speed among completers' as hypothesis,won <= opened+interval '10 minutes' as exposed,retained
 from e where won is not null
 union all
 select 'H02 first-session failures among first-day starters',session_fails>=2,retained
 from e where started is not null
)
select hypothesis,exposed,count(*) as users,countif(retained) as returned from labels group by all order by all
