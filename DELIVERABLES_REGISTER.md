# Deliverables register

| Engagement outputs | Delivered files | Acceptance and dependencies |
|---|---|---|
| 1–2. Source review | docs/source_register.csv | Source coverage and limitations documented. |
| 3–6. Simulated brief, requirements, SCQA, issue tree and hypotheses | docs/Engagement.md, REQUIREMENTS_TRACEABILITY.csv, docs/hypotheses.csv | Eight hypotheses have documented outcomes and evidence boundaries. |
| 7–8. Dataset and extraction | config.json, src/adopt/inputs.py, src/adopt/bigquery_extract.py, sql/extraction/ | Real row-level public extracts acquired and reconciled. Direct Google authentication and verification remain optional external steps. |
| 9–12. Pipeline, warehouse, transformation and tests | src/adopt/, dbt_adopt/, data/adopt_aggregates.duckdb, tests/, docs/QA.md | Linux build executed from a locked environment. The shareable database contains aggregate data. A full rebuild creates the local event-level database. |
| 13–14. Taxonomy, KPIs and SQL | data/aggregates/event_taxonomy.csv, docs/KPI_Dictionary.csv, sql/analysis/, dbt_adopt/models/ | 37 observed event types reconciled. Unsupported measures are identified in the dictionary. |
| 15–18. Journey, funnel, activation and friction | notebooks/02_journeys_and_activation.ipynb, notebooks/04_friction_and_feature_adoption.ipynb, data/aggregates/ | Ordered within-mode win, player-level level gaps, clean-anchor and missing-order sensitivities calculated. |
| 19–21. Cohorts, segmentation and inference | notebooks/03_retention_and_cohorts.ipynb, notebooks/05_statistical_validation.ipynb, src/adopt/statistics.py | Non-ML segment rules, eligible D1–D30, effect sizes, intervals and adjusted tests. |
| 22–24. Recommendations, experiments and scenario model | docs/backlog.csv, docs/Experiments_and_roadmap.md, docs/experiment_power.csv, deliverables/Intervention_Scenarios.xlsx | Three controlled study designs; inputs and assumptions are editable. Effectiveness requires field testing. |
| 25–26. Power BI and decision app | dashboards/power_bi/, app/streamlit_app.py | Power BI DAX, Power Query and assembly guide with native acceptance pending. Streamlit checked through AppTest. |
| 27–28. Product backlog and implementation | docs/backlog.csv, docs/Experiments_and_roadmap.md, docs/Risks.csv, docs/Tracking.md | Priorities, owners, 90-day proposal, guardrails and rollback criteria documented. |
| 29–32. Executive and technical handover | deliverables/Executive_Memo.pdf, deliverables/Leadership_Brief.pptx, deliverables/Consulting_Report.pdf, docs/Source_and_setup.md, docs/Methods_and_data.md, docs/Architecture.md | One-page memo, 13-slide briefing, seven-page report and technical instructions. |
| 33–35. Repository and case study | README.md, locks/, portfolio/index.html | Reproducible setup and offline case study. |
| 36–38. Final review | docs/QA.md, EVIDENCE_REGISTER.csv, BLOCKERS.md | Findings, limitations and outstanding checks. |
