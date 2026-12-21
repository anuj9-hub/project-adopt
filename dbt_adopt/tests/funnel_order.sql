select * from {{ ref('int_funnel') }}
where (won is not null and (started is null or won<=started))
   or (repeated is not null and (won is null or repeated<=won))
   or repeated>=opened+hours*interval '1 hour'
