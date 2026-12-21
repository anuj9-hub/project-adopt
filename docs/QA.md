# Quality assurance

The local historical analysis ran on versioned public extracts of the obfuscated Flood-It! sample. Status below distinguishes checks executed against the actual data, tests using a synthetic fixture and acceptance checks that need access to another system.

| Check | Outcome and scope |
|---|---|
| Source and grain | Counted 5,700,000 event rows and 15,175 distinct user keys. Independently published per-user totals matched for all 15,175 keys. All 37 event-name totals reconciled. |
| Timestamp handling | 114 source-property dates and 115 touched UTC dates. Incomplete entry and outcome windows excluded. Exact-day and rolling results are stored separately. |
| Event quality exceptions | 207 extra identical user/time/event/level signatures. Raw rows retained. 34,128 events have a later first-touch timestamp. Earliest recorded first_open anchors the funnel. |
| Join and ordering sensitivity | 1,841 eligible users have earlier recorded gameplay. Excluding them gives 79/1,110 versus 17/1,113 D7 returns. 130 any-win users lack a qualifying earlier same-mode start. |
| dbt data quality | 15 warehouse models built successfully; nine dbt tests passed. Individual statuses are in data/aggregates/dbt_checks.json. |
| Historical funnels and cohorts | 24h stages reconcile to 4,218 / 3,472 / 2,374 / 2,119. D7 reconciles to 199/3,963. Rates use sums of numerators and denominators. |
| Statistical estimates | Two-sided Fisher comparisons at user level, Holm adjustment within scope and Newcombe risk-difference intervals. Platform and week sensitivity covered 3,939 of 3,963 D7-eligible users. |
| Clean environment | Installed the Linux Conda system lock and Python package lock in an isolated environment, rebuilt the full event database and ran the diagnostic exports. Windows locks were resolved for reproduction. |
| Regression and app tests | Six pytest tests passed in the clean environment. A clearly marked synthetic fixture covers duplicate signals, events tied in time, mode mismatches and D7 censoring. AppTest checked rendering and an Android filter interaction. |
| Jupyter notebooks | Six notebooks are valid notebook documents; all code cells ran in fresh in-process kernels. The hosted environment blocked socket-based browser-to-kernel sessions. A Windows Navigator launch remains a manual check. |
| Power BI | Source marts and unfiltered and Android control totals are available. Native Windows Desktop import, DAX evaluation, layout and drill-through validation remain outstanding. |
| Consulting deliverables | One-page PDF memo, seven-page PDF report and 13-slide briefing rendered for review. No slide reported an intervention as deployed. |
| Workbook | Checked cached scenario totals independently for all three cases. The base case projects 200 extra first-day winners and 11.28 D7 returns under its stated assumptions. |
| Publication | The archive distributes scripts, project documents, aggregates and reproducible inputs by URL. Raw events and individual-level data are excluded. No results are claimed from a real experiment, Windows Desktop run or public deployment. |

When reproducing, run the CLI, diagnostic exports, pytest, and notebooks in order. Compare the new figures against the historical controls before presenting the results. The remaining direct Google, Windows and client-side checks are listed in BLOCKERS.md.

The handover check reopened all 33 aggregate database tables and matched their row counts to the export manifest. It independently recomputed D7 from the raw event rows as 199/3,963. Local README links, portfolio anchors and all chart files resolve. Spreadsheet recalculation on an edited copy confirmed the zero-volume, zero-reach and near-saturation cases. The untouched workbook retains the three original scenarios.

The offline portfolio also passed browser checks for desktop rendering, a 390-pixel mobile viewport, all embedded chart images and the expandable sensitivity explanation.
