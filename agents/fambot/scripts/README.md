# Fambot — Scripts

[Fambot overview](../README.md) | [All agents](../../README.md)

Safe, offline, standard-library Python utilities for family logistics notes and CSV files. Read-only, stdout only, no network, no secrets. Run any script with --help.

**Count: 20** (measured at generation; recount before quoting).

- [Digest Item Extractor](digest_item_extractor.py) — Classify lines of a saved evening plan into do, bring, and coming-up items with any dates found
- [Permission Slip Tracker](permission_slip_tracker.py) — Read a CSV of permission slips and list them by due date with overdue flags
- [RSVP Tally](rsvp_tally.py) — Count RSVP answers from a CSV and list replies still open past their reply-by date
- [Deadline Countdown](deadline_countdown.py) — Sort named deadlines by days remaining from a reference date
- [Assignment Balancer](assignment_balancer.py) — Count tasks per parent in a CSV and suggest owners for unassigned tasks
- [Week View Builder](week_view_builder.py) — Group a CSV of family events into a day-by-day week view
- [Duplicate Event Finder](duplicate_event_finder.py) — Find likely duplicate calendar entries in a CSV by normalised title and date
- [Bring List Extractor](bring_list_extractor.py) — Pull bring, wear, and pack lines out of saved school email text
- [School Email Classifier](school_email_classifier.py) — Classify school email text into slip, RSVP, closure, theme, sign-up, or form
- [Digest Noise Scorer](digest_noise_scorer.py) — Score a saved digest for repeated lines and already-done items
- [Calendar Conflict Checker](calendar_conflict_checker.py) — Find overlapping events in a CSV of start and end times
- [Early Dismissal Planner](early_dismissal_planner.py) — Compute leave-by time from dismissal time, travel minutes, and buffer
- [Theme Day Checklist](theme_day_checklist.py) — Build an evening-before checklist from theme requirements you supply
- [Sign-Up Deadline Sorter](signup_deadline_sorter.py) — Sort sign-ups by closing date and show the gap before each event
- [Task Check-Off Log](task_checkoff_log.py) — Summarise done and open family tasks per parent from a CSV
- [Beta Feedback Summarizer](beta_feedback_summarizer.py) — Count beta feedback entries by category and repeat status from a CSV
- [Connection Register Validator](connection_register_validator.py) — Check a connection register CSV for missing scope or revocation details
- [Quiet Hours Checker](quiet_hours_checker.py) — Test whether a proposed notification time falls inside family quiet hours
- [Missed Item Audit](missed_item_audit.py) — Compare expected items with digest lines to find misses and extras
- [Family Roster Validator](family_roster_validator.py) — Validate a child, school, and inbox roster CSV for gaps and duplicates

---
*Unofficial community reference for Fambot (beta), original writing under the repository MIT licence. Documented capabilities are vendor claims checked 2026-12-25; anything unconfirmed is marked NOT VERIFIED. Fambot states it does not send email or edit calendars without permission — the parent always sends, signs, pays, and confirms.*
