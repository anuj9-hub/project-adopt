select cohort_week,platform,count(*) as eligible,countif(quick_starts>0) as tried_quickplay,
       countif(quick_starts>1) as repeated_quickplay,countif(extra_steps>0) as used_extra_steps,
       countif(exceptions>0) as saw_exception
from {{ ref('fact_adoption') }} group by all
