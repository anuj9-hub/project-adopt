with w as (
 select a.user_id,a.won,
  min(g.event_ts) filter(where starts_with(g.event_name,'level_complete')) as any_win
 from fact_adoption a left join stg_game g on a.user_id=g.user_id and g.event_ts>=a.opened
 and g.event_ts<a.opened+interval '24 hours' group by all
)
select count(*) as eligible,count(any_win) as any_win,count(won) as ordered_win,
       countif(any_win is not null and won is null) as wins_missing_observed_order from w
