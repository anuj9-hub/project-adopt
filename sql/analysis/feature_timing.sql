select g.event_name,count(distinct c.user_id) as users,median(date_diff('second',c.opened,g.first_use)/60.) as median_first_use_minutes
from fact_adoption c join lateral (
 select event_name,min(event_ts) as first_use from stg_game g where g.user_id=c.user_id
 and g.event_ts>=c.opened and g.event_ts<c.opened+interval '24 hours'
 and event_name in ('level_start_quickplay','use_extra_steps','challenge_a_friend') group by event_name
) g on true group by g.event_name
