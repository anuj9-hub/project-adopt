-- Collapse indistinguishable gameplay signals only. Raw counts retain every row.
select user_id, event_ts, event_name, level
from {{ source('bronze','raw_events') }}
where event_name in (
    'level_start','level_start_quickplay','level_complete','level_complete_quickplay',
    'level_fail','level_fail_quickplay','level_retry','level_retry_quickplay',
    'level_reset','level_reset_quickplay','use_extra_steps','challenge_a_friend','app_exception'
)
and user_id is not null and event_ts is not null
group by all
