with days as (
 select *,lag(day) over(partition by user_id order by day) as prior_day from int_daily_play
), eligible as (
 select user_id,day,lead(day) over(partition by user_id order by day) as next_play_day from days
)
select count(*) as starting_user_days,countif((next_play_day is null or next_play_day-day>=15)) as dormant_starts,
 countif(next_play_day-day between 15 and 30) as reactivated_in_window
from eligible where day+30 <= (select max(event_ts::date)-1 from raw_events)
