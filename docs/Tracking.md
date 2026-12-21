# Instrumentation and usability protocol

**Decision to validate** Why is a start followed by no recorded win? A game can be abandoned, lost, restarted, completed without delivering telemetry or played across the observation boundary.

| Event to add or verify | Trigger and fields | QA evidence |
|---|---|---|
| board_visible | Board fully rendered, include mode, level/board, app build and monotonic event index | One impression per presentation, separate from a start |
| attempt_started | Player makes the first valid move; mint attempt_id and include anonymous app instance, mode and level | Join every completion, failure, reset or exit to exactly one start; compare with local traces |
| attempt_ended | Terminal state displayed; outcome success/fail/reset/exit and elapsed_ms | Handle offline uploads and background interruptions; allow unknown terminal state |
| help_shown / help_used | Distinguish offer, dismissal and completed example | Attach experiment assignment and attempt ID only after recorded exposure |
| resume_offered / resume_used | Tile displayed or used after measured win | Link to previous level without storing personal information |

Suggested A/A gate for a current instrumented build: ≥99% unique assignment, ≥98% of sampled completed attempts have matching start and terminal, and no diagnostic sample-ratio mismatch. These are proposed thresholds. Review whether they are realistic for offline play.

In moderated usability sessions ask participants to explain the goal, play one puzzle unaided and describe the outcome. Observe where they hesitate before offering help. Use consented recordings and de-identified notes. Collect version, mode and attempt timestamps so a researcher can compare the observed interaction with recorded telemetry. The deliverable contains no invented participant responses.
