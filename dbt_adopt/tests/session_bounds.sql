select * from {{ ref('int_sessions') }} where ended < started or moments < 1
