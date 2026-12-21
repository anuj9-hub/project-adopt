# Analysis contract

## Inputs and grain

The original source is Google's historical Flood-It! Firebase export, available at `firebase-public-project.analytics_153293282.events_*`. Input A is Mạnh Hùng Nguyễn's version 2 event projection. The loader reads only seven Parquet files. Input B contains independently extracted user metadata, daily inventory, event counts and parameter counts from VuHongVi's repository. Input C supplies first-open app version, platform and device category from molinazhang's published extraction. The calculation discards all external behavioural labels. See `config.json` for immutable paths and per-file SHA-256 digests.

| Object | Grain and key | Upstream and purpose | Expected grain checks |
|---|---|---|---|
| raw_events | Event row without a guaranteed unique event ID | Seven Parquet partitions, 5 source fields | 5,700,000 rows. Preserve all for inventory |
| raw_users | One pseudonymous source key per player | Source B, first observed platform/source/country | 15,175 unique rows. Every event count per user reconciles |
| raw_versions | One first-open user key | Source C, restricted to version, platform and device | Unique IDs. Missing metadata forms an explicit Unknown group |
| stg_game | User, time, event, level | Distinct decision-relevant signals | Reduces indistinguishable gameplay duplicates without globally removing raw rows |
| int_sessions | User and inferred session number | Ordered foreground moments | New inferred session after 30 idle minutes. Earlier activity can belong to the same session as the anchor |
| int_cohort | One recorded first-open user with full UTC entry day | Earliest recorded first_open per ID | 4,292 rows. Repeated opens do not create new users |
| int_funnel | User and horizon | Ordered signals within 1, 6 or 24 hours | Strict increase in time. Match start and win mode. Any later mode may count as replay |
| int_daily_play | User and UTC play day | Starts, wins, failures and retries | Each active day counted once |
| fact_adoption | One player with all 24 hours observable | Cohort joined to ordered funnel, sessions and feature signals | 4,218 rows. Excludes partial last-day follow-up |
| fact_retention | User and eligible checkpoint | Full-day cohort joined to day grid | One row per observable D1, D3, D7, D14 or D30 |
| mart_* | Aggregate grains by cohort, platform, channel or level | Consult model SQL for exact keys | Counts add only at their stated grain. Never sum distinct users over multiple levels or horizons |

All warehouse objects are rebuilt from the static input versions. A complete warehouse is staged before replacing the previous one. Core relationships are raw user → many events, cohort user → several funnel horizons and retention checkpoints, and cohort user → one 24-hour adoption row. Avoid fact-to-fact joins at mixed horizons. A 16-hex prefix of MD5 is used solely to reconcile the same public source between A and B. Unique keys, complete matching and identical event totals are checked before joining. No raw identifiers are included in the handover archive.

## Calendars and interpretation

The published daily table inventory spans 12 June through 3 October 2018, 114 tables of 50,000 events each. UTC event timestamps span parts of 12 June and 4 October. Analyses use complete UTC dates 13 June through 3 October inclusive, and additionally require full 24-hour follow-up for activation. An offset from the source property day is expected. The static export is not a census of product use. Counts belong to the sample and pseudonymous app instances can differ from people.

First open is an observed anchor. Earlier play can occur in this obfuscated export. Raw timestamp order uses strict inequalities for funnel stages. Tied path events become one bundle. The funnel allows a win after an earlier start in the same mode within the window, even across attempts. Only a new same-mode attempt ID could resolve attempt-level success. Non-completion means absence of a recorded matching win within the analysis window.

Retention uses exact UTC calendar days after the first-open date. A play signal requires a start, complete, fail or retry event in normal mode or quickplay. Passive events, screen views and app removal do not count. Rolling retention means any qualifying play on or after the checkpoint through the final full date. Later entry cohorts have less opportunity to roll forward, so compare rolling rates within matched follow-up periods. Only D7 or later outcomes are used with 24-hour exposure groups.

## Statistical reading

For each of four early behaviours the null is equal D7 gameplay probability and the two-sided alternative is a difference. Each player contributes once per comparison. Two-sided Fisher exact tests accommodate small subgroup counts. The risk difference is exposed minus reference. The Newcombe interval subtracts two independent binomial proportions. Holm correction controls four p-values within each scope. The overall population is primary; platform readouts are exploratory. Pointwise 95% intervals are unadjusted. A 2 percentage-point difference is a proposed practical screening threshold, subject to product review. A small p-value does not assign causality or establish that moving a player into the exposed group will change their outcome.

The clean-anchor sensitivity excludes every user with earlier observed start, win or fail. The adjusted comparison directly standardizes D7 rates to the combined platform-by-entry-week mix in cells with at least 10 players per group. Additional diagnostics compare early versus late wins within winners and repeated first-session failures within starters. These conditional checks answer different questions and are descriptive.

## Missing information

Consent/identity stitching, self-reported acquisition intent, level screenshot, device performance, release dates, stable attempt identifiers, crash severity and feature impressions are unavailable. No observed crash or defined consent event is inferred from absence. Session IDs are absent from the slim extract. First-open version metadata is incomplete for late cohorts. Trust the baseline at its stated grain and validate instrumentation on a current release before prioritizing a fix.
