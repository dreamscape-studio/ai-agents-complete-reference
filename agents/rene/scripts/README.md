# Rene — Scripts

[Rene overview](../README.md)

20 safe, standard-library-only Python helpers. They read local files or arguments, make no network calls, and never touch your Rene account. Each supports `--help`. Health-adjacent scripts are general scheduling information only, not medical advice.

- [`sleep-window-calculator.py`](sleep-window-calculator.py) — Compute a wind-down start from wake time and target sleep duration (general scheduling only). Run with `--help`.
- [`calendar-gap-finder.py`](calendar-gap-finder.py) — Find free gaps in a simple busy-times CSV (start,end HH:MM). Run with `--help`.
- [`reminder-deduplicator.py`](reminder-deduplicator.py) — Deduplicate reminder lines, keeping first occurrence and reporting drops. Run with `--help`.
- [`follow-up-tracker.py`](follow-up-tracker.py) — List overdue follow-ups from CSV: person,topic,promised(YYYY-MM-DD),chases. Run with `--help`.
- [`health-consent-register-check.py`](health-consent-register-check.py) — Validate a health-category consent register CSV: category,purpose,review_date. Run with `--help`.
- [`prompt-approval-linter.py`](prompt-approval-linter.py) — Lint a Rene prompt for approval gate, timezone, and evidence wording. Run with `--help`.
- [`quiet-hours-checker.py`](quiet-hours-checker.py) — Check whether a HH:MM time falls inside quiet hours (may wrap midnight). Run with `--help`.
- [`weekly-review-summariser.py`](weekly-review-summariser.py) — Summarise a week log CSV: date,type,note with type counts. Run with `--help`.
- [`timezone-table-builder.py`](timezone-table-builder.py) — Build a two-zone time table for given local times (fixed offsets, labelled). Run with `--help`.
- [`cost-ceiling-tracker.py`](cost-ceiling-tracker.py) — Total plan+credits+purchases CSV against a monthly ceiling. Run with `--help`.
- [`delegation-brief-builder.py`](delegation-brief-builder.py) — Build a delegation brief from command-line fields. Run with `--help`.
- [`connection-register-validator.py`](connection-register-validator.py) — Validate connection register CSV: service,scope,purpose,revoke,connected_on. Run with `--help`.
- [`markdown-link-checker.py`](markdown-link-checker.py) — Check relative markdown links under a directory resolve to files. Run with `--help`.
- [`step-window-planner.py`](step-window-planner.py) — Split a general activity goal into walking windows between meetings (general info). Run with `--help`.
- [`inbox-triage-scorer.py`](inbox-triage-scorer.py) — Score inbox CSV (sender,subject,deadline_days) by urgency for decision shortlist. Run with `--help`.
- [`travel-cascade-planner.py`](travel-cascade-planner.py) — Shift anchored plan items by a delay and list what crosses a cutoff. Run with `--help`.
- [`memory-correction-logger.py`](memory-correction-logger.py) — Append a memory correction to a log file with date and confirmation flag. Run with `--help`.
- [`approval-matrix-checker.py`](approval-matrix-checker.py) — Check an action against a simple approval matrix CSV: action,level. Run with `--help`.
- [`workout-slot-finder.py`](workout-slot-finder.py) — Find gaps fitting a workout plus preparation time (general scheduling). Run with `--help`.
- [`handoff-packet-builder.py`](handoff-packet-builder.py) — Build an agent/person handoff packet; direct agent transfer NOT VERIFIED. Run with `--help`.

---
Original writing for this unofficial reference under the repository MIT licence. Not affiliated with Rene or its maker; official sources win on conflict. Checked 2026-12-25.
