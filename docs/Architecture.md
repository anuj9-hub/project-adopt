# How the analysis is built

The historical source is event-grain. The decision is player-grain. Most reconciliation errors arise when an analyst joins several events, funnel horizons and retention checkpoints without bringing them to a common grain first.

## Data lineage

```mermaid
flowchart TD
  A["Public event partitions"] --> D["DuckDB source tables"]
  B["User metadata and source controls"] --> D
  C["First-open version metadata"] --> D
  D --> E["dbt cohort and event models"]
  E --> F["Ordered activation and eligible retention"]
  F --> G["Aggregate marts"]
  G --> H["Jupyter and statistical evidence"]
  G --> I["Streamlit and Power BI"]
  H --> J["Experiment and decision handover"]
  I --> J
```

## Entity relationships

```mermaid
erDiagram
  RAW_USERS ||--o{ RAW_EVENTS : describes
  RAW_USERS ||--o| INT_COHORT : qualifies
  INT_COHORT ||--o{ INT_FUNNEL : has_horizons
  INT_COHORT ||--o{ FACT_RETENTION : has_checkpoints
  INT_COHORT ||--o| FACT_ADOPTION : has_full_day
  RAW_USERS ||--o{ INT_DAILY_PLAY : plays_on
  RAW_USERS ||--o{ INT_SESSIONS : has_visits
```

The source metadata key is a documented hash of the event user identifier. Each user must join to exactly one metadata row with the same total event count. Filter INT_FUNNEL to one horizon and FACT_RETENTION to one checkpoint before joining at user grain. The app, notebooks and Power BI package share the resulting aggregate marts.
