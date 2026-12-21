# Build the local Power BI report

1. Extract the repository to a local folder. Open Power BI Desktop and start a blank file. In Transform Data > Manage Parameters, add a Text parameter named `ProjectRoot`, equal to the absolute project folder without a trailing slash.
2. For each file in `queries/`, create a Blank Query, open Advanced Editor, paste its content and name it exactly as the file stem. Each M query imports one aggregate with explicit types and the en-US locale. Close & Apply. The tracker query reads the backlog from docs.
3. In Modeling > New table, create the three dimensions in `Dimensions.dax`. Mark Week as a Date column. Disable auto-created relationships and use the model below. Add each measure from `Measures.dax` individually. Format rates as percentages with two decimals. Counts use whole numbers with separators.
4. Create the report pages in the table below. Use a white canvas, dark green for observed counts and amber for possible friction. Add axes, units and eligible population in tooltips. Use single-select checkpoint for rates. Place a reset-filters bookmark on each page.
5. Save locally. Compare the unfiltered report with the verification table and with notebook 02. Apply the Android slicer and repeat the reconciliation. Record the Desktop version and results. Native Desktop execution requires a Windows installation.

## Model

Connect DimPlatform[Platform] 1:* to each fact that has platform. Connect DimWeek[Week] 1:* to each fact with cohort_week. Connect DimChannel[Channel] 1:* only to mart_funnel, mart_retention and mart_segments. Use single-direction filters from the dimensions. The weekly winners table uses activity-week dates and stays independent of cohort week. The backlog and statistical evidence also remain independent. A level can contain the same user as another level, so a level total means player-level pairs. Count measures must never add multiple funnel horizons or retention checkpoints.

| Page | Question | Visual fields and interactions |
|---|---|---|
| 1. Product health | Are players reaching a first win and coming back? | Cards [Activation rate] and [D7 gameplay rate], line mart_weekly[week] vs [Weekly winners]. Latest periods can be partial; show coverage. |
| 2. Acquisition | Which first-observed sources are comparable? | DimPlatform rows, DimChannel columns, [Eligible first opens] and [Activation rate]; drill through to cohort week. |
| 3. Activation | Which step loses the most players? | Four cards or funnel using [Eligible first opens], [Game starters], [First-day winners], [Replay starters]. Add [Start to win loss]. Show the recorded 24-hour horizon. |
| 4. Journeys | Which action usually follows the first action? | Matrix action / next_action, sum(users), filter step=1. Drill through on platform and cohort week. |
| 5. Friction | Which levels generate the most unpaired starts? | Ranked level bar by sum(no_win), tooltip starters, [Level gap rate] and repeated_failures. Disable total for rates that would imply unique players. |
| 6. Retention | Which cohorts have enough D7 follow-up? | Matrix cohort_week × day_n with [Checkpoint return rate] and eligible; line D1–D30; segment table users and retained_d7. Leave censored cells blank. |
| 7. Features and releases | Where should Engineering inspect the mix? | [Quickplay trial rate] and matrix platform × app_version with [Release activation], users and exception_users. Distinguish Unknown values. |
| 8. Intervention | What should be investigated and owned next? | Table backlog[id, proposal, owner, dependency, acceptance]; evidence table statistics[exposure, difference, low95, high95] filtered to scope=All. The workbook and Streamlit provide the editable scenario model. |

## Acceptance controls

| Selection | Eligible opens | Starts | Ordered wins | D7 eligible | D7 players |
|---|---:|---:|---:|---:|---:|
| All | 4,218 | 3,472 | 2,374 | 3,963 | 199 |
| Android | 2,828 | See mart_funnel, hours=24 | 1,632 | 2,650 | 127 |

Historical SQL controls are tested. Record the native report numbers after assembly. Never average row-level percentages or sum weekly distinct winners across time to obtain monthly distinct users.
