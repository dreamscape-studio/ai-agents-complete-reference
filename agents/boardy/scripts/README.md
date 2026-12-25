# Boardy — scripts

[Boardy reference](../README.md) | [Sources](../sources.md)

> Unofficial community reference, checked 2026-12-25. Safe local helpers: Python standard library only, no network, no credentials, no destructive actions. Run any script with `--help`.

- [ask_brief_builder.py](ask_brief_builder.py) — Build a Boardy ask brief in Markdown from command-line fields.
- [intro_tracker_summary.py](intro_tracker_summary.py) — Summarise a local CSV introduction tracker by status.
- [followup_due.py](followup_due.py) — List tracker rows whose follow-up date is due.
- [match_score.py](match_score.py) — Score a proposed match from weighted fit inputs (0-5 each).
- [consent_gate.py](consent_gate.py) — Check consent readiness answers (yes/no) and report blockers.
- [cap_planner.py](cap_planner.py) — Allocate a daily introduction cap across ranked asks.
- [brief_clarity_lint.py](brief_clarity_lint.py) — Flag vague words and missing sections in an ask brief file.
- [profile_consistency.py](profile_consistency.py) — Compare brief fields against profile fields in a JSON file.
- [meeting_prep.py](meeting_prep.py) — Generate a 30-minute meeting agenda from goal and questions.
- [timezone_overlap.py](timezone_overlap.py) — Find overlapping humane hours between two UTC offsets.
- [reciprocity_ledger.py](reciprocity_ledger.py) — Balance help given vs received from a local CSV ledger.
- [decline_message.py](decline_message.py) — Generate a polite decline message for a proposed match.
- [optin_message.py](optin_message.py) — Generate a double opt-in introduction request message.
- [outcome_stats.py](outcome_stats.py) — Compute opt-in and meeting rates from a tracker CSV.
- [ask_priority_ranker.py](ask_priority_ranker.py) — Rank asks by urgency and value scores from name:urgency:value items.
- [privacy_redactor.py](privacy_redactor.py) — Redact emails and phone-like numbers from a text file to stdout.
- [intro_email_drafter.py](intro_email_drafter.py) — Draft a first reply after a double opt-in introduction.
- [calendar_cc_drafter.py](calendar_cc_drafter.py) — Draft a disclosed CC-scheduling email note.
- [weekly_review.py](weekly_review.py) — Summarise tracker activity counts for a weekly review.
- [local_link_checker.py](local_link_checker.py) — Check relative Markdown links under a directory resolve (read-only).
