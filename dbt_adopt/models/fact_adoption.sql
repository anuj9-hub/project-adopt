with early as (
    select c.user_id, count(*) filter (where starts_with(g.event_name,'level_fail')) as failures,
           count(*) filter (where starts_with(g.event_name,'level_retry')) as retries,
           count(*) filter (where g.event_name='level_start_quickplay') as quick_starts,
           count(*) filter (where g.event_name='use_extra_steps') as extra_steps,
           count(*) filter (where g.event_name='app_exception') as exceptions,
           min(g.event_ts) filter (where starts_with(g.event_name,'level_start')) as first_start
    from {{ ref('int_cohort') }} c left join {{ ref('stg_game') }} g
      on c.user_id=g.user_id and g.event_ts>=c.opened and g.event_ts<c.opened+interval '24 hours'
    group by c.user_id
)
select c.*, f.started, f.won, f.repeated, early.failures,early.retries,early.quick_starts,
       early.extra_steps,early.exceptions,s.ended as first_session_end,
       case when f.won is not null then 'Completed a game'
            when early.failures>=2 then 'Repeated failure without completion'
            when f.started is not null then 'Started without completion'
            else 'No observed start' end as segment
from {{ ref('int_cohort') }} c join {{ ref('int_funnel') }} f on c.user_id=f.user_id and f.hours=24
join early on c.user_id=early.user_id
left join {{ ref('int_sessions') }} s on c.user_id=s.user_id and c.opened between s.started and s.ended
