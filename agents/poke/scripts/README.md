# Poke — Scripts

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../README.md](../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

20 safe, offline, standard-library-only Python utilities for Poke users: quiet hours, deduping reminders, approval and credit ledgers, conflict scans, errand briefs. None of them contacts Poke or any network; they work on text and CSV files you supply. Run any with `--help`.

- [Quiet Hours Check](quiet_hours_check.py) — Check whether a time falls inside a quiet-hours window (may wrap midnight).
- [Reminder Dedupe](reminder_dedupe.py) — Remove duplicate reminder lines (case/space-insensitive), keep first order.
- [Message Length Linter](message_length_linter.py) — Lint a draft text to Poke: length, question count, missing approval gate.
- [Approval Ledger](approval_ledger.py) — Summarise an approvals CSV (columns: date,decision,status,amount).
- [Ultra Credit Budget](credit_budget.py) — Project Ultra credit burn to month end and flag reserve breaches.
- [Timezone Shift](timezone_shift.py) — Convert a local datetime between IANA timezones (stdlib zoneinfo).
- [Calendar Conflict Scan](calendar_conflict_scan.py) — Find overlapping events and too-small gaps in a CSV (title,start,end ISO).
- [Inbox Triage Score](inbox_triage_score.py) — Score inbox CSV rows (sender,subject,days_waiting,vip) for decision order.
- [Recipe Schedule Preview](recipe_schedule_preview.py) — Preview next run dates for a daily or weekly Recipe schedule.
- [Proactive Digest Builder](proactive_digest_builder.py) — Group notes (priority|text per line) into a decisions-first digest.
- [Follow-Up Due](followup_due.py) — List follow-ups due from a CSV (person,matter,last_contact,chases).
- [Channel Message Splitter](channel_message_splitter.py) — Split a long message into numbered chunks that fit a character limit.
- [Standing Rules Validator](standing_rules_validator.py) — Check a standing-rules text file covers the required sections.
- [Human Errand Brief Builder](human_errand_brief.py) — Build a stranger-ready Ultra human-errand brief; refuses missing caps.
- [Memory Correction Log](memory_correction_log.py) — Diff two memory lists (one fact per line): added, removed, kept.
- [Escalation Timer](escalation_timer.py) — Minutes until an escalation deadline, with overdue flag.
- [Weekly Review Stats](weekly_review_stats.py) — Stats from a task CSV (task,status,cost,minutes_saved).
- [Integration Register Audit](integration_register_audit.py) — Flag stale connections in a register CSV (service,scope,last_checked).
- [Prompt Variable Checker](prompt_variable_checker.py) — Find unfilled [bracketed] variables in a prompt before you send it.
- [Notification Budget](notification_budget.py) — Check proactive alert counts per Recipe against a daily noise budget.

[Poke overview](../README.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.
