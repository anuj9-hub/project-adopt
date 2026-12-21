select 1 as failure where
(select sum(opened) from {{ ref('mart_funnel') }} where hours=24)<>(select count(*) from {{ ref('fact_adoption') }})
or (select sum(returned) from {{ ref('mart_retention') }})<>(select countif(retained) from {{ ref('fact_retention') }})
