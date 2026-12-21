with per_user as (
 select date_trunc('month',day)::date as activity_month,user_id,count(*) as played_days from int_daily_play group by all
), per_day as (
 select day,count(*) as dau from int_daily_play group by day
)
select p.activity_month,count(*) as active_players,avg(p.played_days) as mean_playing_days,
 (select avg(d.dau) from per_day d where date_trunc('month',d.day)=p.activity_month)/count(*) as mean_dau_over_mau
from per_user p group by p.activity_month order by p.activity_month
