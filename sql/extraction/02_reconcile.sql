SELECT COUNT(*) AS events, COUNT(DISTINCT user_pseudo_id) AS users,
       COUNT(DISTINCT _TABLE_SUFFIX) AS daily_tables, COUNTIF(user_pseudo_id IS NULL) AS missing_ids,
       MIN(TIMESTAMP_MICROS(event_timestamp)) AS earliest_utc,
       MAX(TIMESTAMP_MICROS(event_timestamp)) AS latest_utc
FROM `firebase-public-project.analytics_153293282.events_*`
WHERE _TABLE_SUFFIX BETWEEN '20180612' AND '20181003'
