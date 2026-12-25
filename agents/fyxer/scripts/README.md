# Fyxer scripts index

[Fyxer reference](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

Safe standard-library-only Python helpers, offline and read-only, checked 2026-12-25. 20 items. Run any with `--help`.

- [credit_estimator.py](credit_estimator.py) — Estimate monthly Fyxer credits from emails, recording hours, chat messages, and Flow runs.
- [plan_cost_calculator.py](plan_cost_calculator.py) — Compare Fyxer Free, Pro, and Team cost for a seat count, monthly versus annual billing.
- [trial_countdown.py](trial_countdown.py) — Show days left in a 7-day Fyxer Team trial from a start date.
- [label_counter.py](label_counter.py) — Count label names in a CSV export with a label column, to audit inbox categorisation.
- [draft_linter.py](draft_linter.py) — Lint a draft email file for missing greeting, sign-off, dates, or placeholder brackets before sending.
- [followup_aging.py](followup_aging.py) — Age follow-ups from a CSV with owner,client,due columns and flag overdue items.
- [meeting_notes_parser.py](meeting_notes_parser.py) — Extract action-like lines (owner colon task) from a meeting summary text file.
- [space_roster_checker.py](space_roster_checker.py) — Check a Space roster CSV (space,member,role) for spaces without an owner.
- [flow_schedule_planner.py](flow_schedule_planner.py) — Estimate monthly Flow runs and credits from a weekday schedule.
- [briefing_builder.py](briefing_builder.py) — Build a morning briefing skeleton from a follow-ups CSV and meetings text file.
- [tone_sample_stats.py](tone_sample_stats.py) — Report sentence length and greeting/sign-off habits from a folder of sent-email text files.
- [viewer_dedupe.py](viewer_dedupe.py) — Deduplicate a Viewer email list file and report duplicates removed.
- [hubspot_note_formatter.py](hubspot_note_formatter.py) — Format a meeting summary file into a tidy HubSpot note with decisions and actions sections.
- [transcript_action_extractor.py](transcript_action_extractor.py) — Extract lines containing commitment verbs from a transcript text file.
- [duplicate_thread_finder.py](duplicate_thread_finder.py) — Find duplicate subject lines in a CSV export with a subject column.
- [credit_burn_forecast.py](credit_burn_forecast.py) — Forecast month-end credit use from credits used so far and day of month.
- [privacy_review_generator.py](privacy_review_generator.py) — Print a Fyxer privacy review checklist tailored by data sensitivity level.
- [seat_audit.py](seat_audit.py) — Audit a seats CSV (name,plan,last_active) for paid seats inactive over 30 days.
- [consent_log_checker.py](consent_log_checker.py) — Check a consent log CSV (client,consent) for clients without recorded notetaker consent.
- [wrap_builder.py](wrap_builder.py) — Build a Friday client wrap skeleton from a Space updates text file.
