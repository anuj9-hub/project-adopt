-- Direct standardization over overlap cells with >=10 exposed and >=10 unexposed.
with s as (
 select a.platform,a.cohort_week,countif(a.won is not null) as n1,countif(a.won is null) as n0,
 countif(a.won is not null and r.retained) as y1,countif(a.won is null and r.retained) as y0
 from fact_adoption a join fact_retention r on a.user_id=r.user_id and r.day_n=7 group by all
)
select count(*) as strata,sum(n1+n0) as covered,
 sum((n1+n0)*y1/n1)/sum(n1+n0) as standardized_win_group,
 sum((n1+n0)*y0/n0)/sum(n1+n0) as standardized_no_win_group
from s where n0>=10 and n1>=10
