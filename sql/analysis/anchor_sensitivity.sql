with pre as (
 select a.user_id,min(g.event_ts) as first_pre_play
 from fact_adoption a left join stg_game g on g.user_id=a.user_id and g.event_ts<a.opened
 and (starts_with(g.event_name,'level_start') or starts_with(g.event_name,'level_complete') or starts_with(g.event_name,'level_fail'))
 group by 1
), population as (
 select a.user_id,a.won,a.opened,r.retained,r.user_id is not null as eligible,
        case when p.first_pre_play is null then 'No earlier recorded play'
             when p.first_pre_play<a.opened-interval '24 hours' then 'Earlier play over 24 hours before'
             else 'Earlier play within 24 hours' end as anchor_quality
 from fact_adoption a join pre p using(user_id)
 left join fact_retention r on a.user_id=r.user_id and r.day_n=7
)
select anchor_quality,won is not null as activated,count(*) as users,countif(eligible) as eligible_d7,
 countif(retained) as returned_d7 from population group by all order by all
