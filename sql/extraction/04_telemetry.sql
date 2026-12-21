SELECT event_name, p.key, COUNT(*) AS occurrences,
       COUNTIF(p.value.int_value IS NOT NULL) AS integer_values,
       COUNTIF(p.value.string_value IS NOT NULL) AS string_values
FROM `firebase-public-project.analytics_153293282.events_*`,
UNNEST(event_params) AS p
WHERE _TABLE_SUFFIX BETWEEN '20180612' AND '20181003'
GROUP BY event_name, p.key ORDER BY occurrences DESC
