select cohort_week,platform,channel,day_n,count(*) as eligible,
       countif(retained) as returned,countif(rolling_retained) as rolling_returned
from {{ ref('fact_retention') }} group by all
