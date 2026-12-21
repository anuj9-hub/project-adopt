# Decisions, experiments and 90-day handover

## Proposed experiment contracts

All three proposals require a fresh baseline and an instrumentation A/A check before launch. Historical denominators below are planning proxies. The study has recorded no randomized outcomes. Assign stable pseudonymous app instances 50/50, stratified by platform and entry week. Exclude staff/test accounts before assignment. Record eligibility, assignment, exposure, version and attempts. Analyze all assigned eligible players in their allocated arm, including those who dismiss help. Keep a persistent assignment across visits.

| ID | Eligibility and decision | Control and treatment | Primary outcome and secondary read | Stop or ship decision |
|---|---|---|---|---|
| E1 | Assign at first open. Should Design add help to the first board? | Current game vs one dismissible example move shown at the first start | 24h ordered first win per assigned opener; secondary D7 gameplay and median time to win among finishers | Proposed +5 pp target. Withhold rollout if D7 or crash guardrails worsen |
| E2 | Randomize on first normal-mode level-1 start during the first 24h. Does goal clarity matter? | Current goal display vs a simple board preview showing the target and move limit | Same-level win before original 24h window closes; secondary retries per starter and player-reported comprehension | Proposed +6 pp. Record remaining time after assignment; stratify or balance late starts |
| E3 | Randomize at first ordered win in the first 24h. Will a resume tile improve replay on day 7? | Current return screen vs an optional, persistent resume tile | D7 gameplay from original first-open date; secondary next start and any play by D7 | Proposed +2 pp. Keep controls until full D7 maturity; review distraction and dismissals |

`experiment_power.csv` gives sample sizes and illustrative duration. Use current eligible traffic when scheduling. Two-sided normal approximation to independent proportions, 80% power and alpha 0.05/3 across the initiative family. E1 needs 2,028 per arm, E2 1,452, E3 4,053. These assume independent instances and stable rates. At assumed daily eligible traffic of 150, 70 and 80, respectively, the complete readouts take roughly 29, 43 and 109 days. E3 may extend beyond the 90-day roadmap.

**Validity and guardrails.** Run experiments sequentially or in mutually exclusive layers to limit contamination. Pre-register outcomes and time horizons. Run an A/A balance check, investigate sample-ratio mismatch at p<0.001, inspect version and source mix, and wait for full outcome maturity with at least two weekly cycles. No early efficacy calls. Proposed operating limits are an absolute increase of 0.5 pp in exception-user rate, a 2 pp decline in D1 gameplay for E1/E2 or a rise in help-related complaints. Review confidence intervals and severity. Stop immediately on confirmed crash regression or assignment corruption. A positive primary result must be directionally consistent, statistically credible and worth the effort. If results are inconclusive, retain control and revisit power or mechanism.

## Sequencing and accountability

| Days | Work and exit gate | Responsible | Accountable | Consulted and informed |
|---|---|---|---|---|
| 1–15 | Verify current event order and coverage against client-side traces. Observe 5–8 consented players across platforms as formative research. Approve metric dictionary. | Analytics engineer, UX researcher | Head of Product | Engineering lead and Growth |
| 16–30 | Validate A/A, then start E1 if attribution is reliable. Estimate current eligible traffic for E2 and E3. | Onboarding PM, analyst | Product lead | QA and Design |
| 31–60 | Complete mature E1 read if enrollment permits. Run E2 in an exclusive population and review weekly guardrails. | Experiment analyst | Product lead | Engineering and Design |
| 61–75 | Decide on a staged 5%, 25%, 50% rollout after evidence review. Keep holdout and rollback switch. | Release owner | Engineering lead | Product, CX, Analytics |
| 76–90 | Transfer definitions, QA, incident owner and weekly review. Continue E3 enrollment only if powered traffic is feasible. | Product analyst | Head of Product | Design, Growth and CX |

**Control plan.** Each week compare a platform cohort's 24-hour activation with the prior 28 days of cohorts. Review a drop of at least five points where n≥100 and prior n≥400. This is a triage rule. A flagged row triggers lineage, volume, platform/version mix and release checks; it is not evidence of a regression. Historical rule output is in `monitor.csv`. If health metrics or tracking fail, freeze rollout, notify the responsible role, revert the flag and repeat the A/A check. Changes to definitions require a versioned contract, before/after reconciliation and notice to downstream dashboard owners.

**Prioritization.** Instrumentation has high decision value and modest assumed effort. First-board assistance is the initial reversible test. Level-1 redesign depends on confirming observed difficulty. A resume feature requires more time and has less direct evidence. Historical eligible counts are available; impact, team capacity and costs remain unknown. The backlog uses ordered priorities, with assumed effort clearly marked. No invented RICE score is reported.
