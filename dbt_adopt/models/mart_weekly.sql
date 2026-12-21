select date_trunc('week',day)::date as week,count(distinct user_id) as playing_users,
       count(distinct user_id) filter (where wins>0) as winners,sum(wins) as completions
from {{ ref('int_daily_play') }} group by all
