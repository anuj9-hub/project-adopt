with playing as (
 select a.user_id,a.platform,a.cohort_week,
     min(g.event_ts) filter(where g.event_name='level_start_quickplay') as quick,
     min(g.event_ts) filter(where g.event_name='level_start') as regular,
     a.won
 from fact_adoption a left join stg_game g on a.user_id=g.user_id and g.event_ts>a.opened
 and g.event_ts<a.opened+interval '24 hours' group by all
)
select case when regular is null and quick is null then 'No start'
            when quick=regular then 'Simultaneous'
            when regular is null or quick<regular then 'Quickplay first'
            else 'Normal mode first' end as first_mode,
 count(*) as users,count(won) as won,count(r.user_id) as eligible_d7,countif(r.retained) as returned_d7
from playing p left join fact_retention r on p.user_id=r.user_id and r.day_n=7 group by 1
