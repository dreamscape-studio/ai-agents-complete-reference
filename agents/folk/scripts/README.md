# Folk — scripts

[Folk reference](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Folk, Nozomio Labs, or Nozomio, Inc. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. This section is original writing under the repository MIT licence; no vendor text is copied.

20 safe stdlib-only Python helpers for Folk routines, watchers, memory audits, and approvals. No network, credentials, or destructive actions. Checked 2026-12-25.

- [quiet_hours_check.py](quiet_hours_check.py) — Check whether a time falls inside Folk quiet hours. Run `python3 quiet_hours_check.py --help`.
- [streak_calculator.py](streak_calculator.py) — Calculate current and longest habit streak from done/miss days. Run `python3 streak_calculator.py --help`.
- [price_watch_threshold.py](price_watch_threshold.py) — Decide if a price alert should fire. Run `python3 price_watch_threshold.py --help`.
- [morning_brief_builder.py](morning_brief_builder.py) — Build a five-line morning brief from supplied fields. Run `python3 morning_brief_builder.py --help`.
- [memory_audit_list.py](memory_audit_list.py) — Turn memory topics into an audit checklist. Run `python3 memory_audit_list.py --help`.
- [nag_schedule.py](nag_schedule.py) — Generate nag times avoiding quiet hours. Run `python3 nag_schedule.py --help`.
- [subscription_total.py](subscription_total.py) — Total monthly subscription costs from name:amount pairs. Run `python3 subscription_total.py --help`.
- [study_sprint_plan.py](study_sprint_plan.py) — Plan study sprints with breaks. Run `python3 study_sprint_plan.py --help`.
- [email_triage_score.py](email_triage_score.py) — Score email urgency from simple signals. Run `python3 email_triage_score.py --help`.
- [calendar_conflict_check.py](calendar_conflict_check.py) — Check two events for overlap in minutes from midnight. Run `python3 calendar_conflict_check.py --help`.
- [flight_delay_alert.py](flight_delay_alert.py) — Decide if a flight delay crosses an alert threshold. Run `python3 flight_delay_alert.py --help`.
- [call_minutes_budget.py](call_minutes_budget.py) — Track voice-call minutes against a monthly budget. Run `python3 call_minutes_budget.py --help`.
- [character_sheet_validator.py](character_sheet_validator.py) — Validate required fields in a character sheet text file. Run `python3 character_sheet_validator.py --help`.
- [skill_spec_validator.py](skill_spec_validator.py) — Validate a Folk skill specification contains trigger/cadence/stop. Run `python3 skill_spec_validator.py --help`.
- [message_length_check.py](message_length_check.py) — Check a Folk brief fits a line/character budget. Run `python3 message_length_check.py --help`.
- [watcher_expiry.py](watcher_expiry.py) — Compute watcher expiry date from start plus days. Run `python3 watcher_expiry.py --help`.
- [habit_log_summary.py](habit_log_summary.py) — Summarise habit log entries done/total. Run `python3 habit_log_summary.py --help`.
- [approval_request_builder.py](approval_request_builder.py) — Build an exact approval request message. Run `python3 approval_request_builder.py --help`.
- [folk_folder_counter.py](folk_folder_counter.py) — Count files per category in a Folk reference folder. Run `python3 folk_folder_counter.py --help`.
- [link_target_check.py](link_target_check.py) — Check relative markdown links in one file resolve. Run `python3 link_target_check.py --help`.
