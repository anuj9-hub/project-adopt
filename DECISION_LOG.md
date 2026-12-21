# Analytical decisions

| Decision | Reason | Consequence |
|---|---|---|
| Use two immutable supplementary exports of the same dataset | Full Google API access required authentication | Audit trail discloses mirror provenance, validates all user event counts and preserves missing version |
| Use first_open and complete UTC horizons | First observed activity includes existing users | Smaller but meaningful eligible population; earlier-play sensitivity retained |
| Require same-mode ordered start and win | Quickplay and normal modes can alternate | 130 any-win users lack an ordered win; estimated activation depends on definition |
| Keep D7 outside ordered funnel | D7 is defined by a calendar window | Each eligible player contributes once per outcome |
| Use timestamp bundles and a 30-minute session proxy | Original event ordering and session IDs unavailable in projection | Sessions, first exits and attempts are approximate |
| Choose DuckDB 1.4.4 and tested dbt versions | Preserve Python adapter compatibility on Conda Python 3.12 | Exact packages pinned separately for Windows and Linux |
| Use local distribution and aggregate-only outputs | Historical source reuse rights and user-level privacy | Real data can be reacquired; no public upload performed |
