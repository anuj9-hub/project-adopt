-- Metadata only. Daily table suffixes use the property's reporting calendar.
SELECT table_name
FROM `firebase-public-project.analytics_153293282.INFORMATION_SCHEMA.TABLES`
WHERE REGEXP_CONTAINS(table_name,r'^events_[0-9]{8}$')
ORDER BY table_name
