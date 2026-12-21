-- Equal timestamps cannot demonstrate ordering. First successful play must match its mode.
with modes as (
    select u.user_id, u.opened, w.hours, m.suffix,
        min(g.event_ts) filter (where g.event_name='level_start'||m.suffix) as started
    from {{ ref('int_cohort') }} u
    cross join (values (1),(6),(24)) w(hours)
    cross join (values (''),('_quickplay')) m(suffix)
    left join {{ ref('stg_game') }} g on u.user_id=g.user_id
       and g.event_ts > u.opened and g.event_ts < u.opened + w.hours * interval '1 hour'
    where u.opened + w.hours * interval '1 hour' <= u.last_full_day + interval '1 day'
    group by all
), wins as (
    select m.*, min(g.event_ts) as won
    from modes m left join {{ ref('stg_game') }} g on g.user_id=m.user_id
       and g.event_name='level_complete'||m.suffix and g.event_ts>m.started
       and g.event_ts < m.opened + m.hours * interval '1 hour'
    group by all
), firsts as (
    select user_id,opened,hours,min(started) as started,min(won) as won
    from wins group by all
)
select f.*, min(g.event_ts) as repeated
from firsts f left join {{ ref('stg_game') }} g on g.user_id=f.user_id
   and g.event_name in ('level_start','level_start_quickplay') and g.event_ts>f.won
   and g.event_ts < f.opened + f.hours * interval '1 hour'
group by all
