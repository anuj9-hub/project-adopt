select user_id, event_ts::date as day,
       count(*) filter (where starts_with(event_name,'level_complete')) as wins
from {{ ref('stg_game') }}
where starts_with(event_name,'level_start') or starts_with(event_name,'level_complete')
   or starts_with(event_name,'level_fail') or starts_with(event_name,'level_retry')
group by all
