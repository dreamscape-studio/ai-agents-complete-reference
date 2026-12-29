# Boardy — scripts

[Boardy reference](../README.md) | [Sources](../sources.md)

> Unofficial community reference, checked 2026-12-25. Safe local helpers: Python standard library only, no network, no credentials, no destructive actions. Run any script with `--help`.

- [Ask brief builder](ask_brief_builder.py) — Build a Boardy ask brief in Markdown from command-line fields.
- [Intro tracker summary](intro_tracker_summary.py) — Summarise a local CSV introduction tracker by status.
- [Followup due](followup_due.py) — List tracker rows whose follow-up date is due.
- [Match score](match_score.py) — Score a proposed match from weighted fit inputs (0-5 each).
- [Consent gate](consent_gate.py) — Check consent readiness answers (yes/no) and report blockers.
- [Cap planner](cap_planner.py) — Allocate a daily introduction cap across ranked asks.
- [Brief clarity lint](brief_clarity_lint.py) — Flag vague words and missing sections in an ask brief file.
- [Profile consistency](profile_consistency.py) — Compare brief fields against profile fields in a JSON file.
- [Meeting prep](meeting_prep.py) — Generate a 30-minute meeting agenda from goal and questions.
- [Timezone overlap](timezone_overlap.py) — Find overlapping humane hours between two UTC offsets.
- [Reciprocity ledger](reciprocity_ledger.py) — Balance help given vs received from a local CSV ledger.
- [Decline message](decline_message.py) — Generate a polite decline message for a proposed match.
- [Optin message](optin_message.py) — Generate a double opt-in introduction request message.
- [Outcome stats](outcome_stats.py) — Compute opt-in and meeting rates from a tracker CSV.
- [Ask priority ranker](ask_priority_ranker.py) — Rank asks by urgency and value scores from name:urgency:value items.
- [Privacy redactor](privacy_redactor.py) — Redact emails and phone-like numbers from a text file to stdout.
- [Intro email drafter](intro_email_drafter.py) — Draft a first reply after a double opt-in introduction.
- [Calendar cc drafter](calendar_cc_drafter.py) — Draft a disclosed CC-scheduling email note.
- [Weekly review](weekly_review.py) — Summarise tracker activity counts for a weekly review.
- [Local link checker](local_link_checker.py) — Check relative Markdown links under a directory resolve (read-only).
