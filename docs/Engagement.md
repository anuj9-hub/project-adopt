# Engagement charter and statement of work

**Sponsor** Head of Product (simulated). **Analyst** Independent portfolio engagement. **Reference product** Flood-It!, a mobile puzzle game. The historical investigation uses public obfuscated analytics. No company commissioned this work or supplied interviews.

## Decision brief

Should the next validation sprint investigate the entry journey, the experience of finishing a game, or acquisition targeting? More installs have little strategic value if players never experience successful play. Conversely, a low return rate can reflect who arrived, what the telemetry captured or whether someone enjoyed a single game and left satisfied. The team needs a defensible decision about what to test.

| SCQA | Engagement interpretation |
|---|---|
| Situation | The product records opens, starts, wins, retries and subsequent activity across two game modes. |
| Complication | Event order is imperfect. The published sample is historical, and group differences can reflect a player's intent. |
| Question | Where is the largest measurable loss, and what evidence would justify changing the product? |
| Answer | Prioritize measuring the start-to-win interval, then test optional first-game guidance. Withhold acquisition reallocations until comparable traffic and current cost data are available. |

## Work order

Deliver the measurement contract, historical baseline, reproducible SQL, decision application, BI assembly package, experiment designs and ownership handover. Product adoption and subsequent play are in scope. Ad spend, profit, demand forecasting, proprietary UX research and live implementations are outside the available evidence. Code, aggregates and public-source instructions constitute the handover. No credentials or payment methods are required for the default route.

| Stakeholder | Simulated requirement | Acceptance evidence |
|---|---|---|
| Head of Product | Choose the first investment and explain opportunity cost | Decision memo states a recommendation, reach, counter-explanation and go/no-go gate |
| Product and Design | Locate a concrete friction point | Ordered start-to-win funnel, level-specific counts and usability protocol |
| Growth | Separate acquisition mix from product effects | Platform-by-source table and overlap caveat |
| Engineering | Recover event-order ambiguity | Tracking specification and reconciliation SQL |
| Product Analytics | Reproduce metrics and evaluate impact | Hash-verified acquisition, dbt tests, notebooks, power calculations and denominators |

## Issue tree and diagnostic logic

1. **Arriving population**. Check platform, source, initial intent proxies and calendar mix. Acquisition quality cannot be inferred from installs alone.
2. **First experience**. Separate an absent start, a start without a recorded win, and a win without another start. Inspect mode, timing and ambiguity at each boundary.
3. **Progression and discovery**. Rank player-level non-completions by reach. Distinguish normal levels from quickplay. Feature use is observable; awareness requires further research.
4. **Technical conditions**. Inspect exception coverage and version-by-platform cohorts. Release dates, device logs and crash severity are missing.
5. **Sustained play**. Evaluate exact-day and rolling gameplay, using one outcome per eligible player. Check the exposure period precedes the outcome.
6. **Telemetry alternatives**. Check duplicated signatures, gaps, first opens after earlier play and missing attempt identifiers before labelling a product fault.

Branches describe decision areas. The same player can contribute to several diagnoses. Loss stages, unlike proposed causes, partition a single ordered funnel.

## So what and validation chain

1,098 first-day starters did not have a subsequent observed same-mode win. This is the largest stage loss and gives Design a narrower place to look than general engagement. Of all eligible players, 130 have a win signal that the strict order rule cannot place. Rewriting the tutorial before confirming attempt coverage could optimize a measurement artefact. Engineering should first test start-result pairing. If coverage is sufficient and players misunderstand the first goal in observed usability sessions, the PM can test one optional example move. A D7 outcome and guardrails determine whether an easier first game translates into repeat use.

In DMAIC terms, the charter defines the decision, the data contract measures it, cohort and sensitivity analyses test explanations, the three proposals describe improvement, and the monitoring and rollback rules establish control.
