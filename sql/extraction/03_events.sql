-- For manual runs set the suffix and, for small CSV downloads, the hash bucket.
-- Use the parameterized API path for complete daily extracts.
SELECT user_pseudo_id AS user_id,event_name,TIMESTAMP_MICROS(event_timestamp) AS event_ts,
  TIMESTAMP_MICROS(user_first_touch_timestamp) AS first_touch,
  (SELECT COALESCE(CAST(p.value.int_value AS FLOAT64),p.value.double_value,CAST(p.value.float_value AS FLOAT64),SAFE_CAST(p.value.string_value AS FLOAT64))
   FROM UNNEST(event_params) AS p WHERE p.key='level' LIMIT 1) AS level
FROM `firebase-public-project.analytics_153293282.events_*`
WHERE _TABLE_SUFFIX=@day
