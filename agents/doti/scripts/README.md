# Doti scripts

[Doti overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Doti or
> Wordbricks, Inc. 20 items, original writing under the repository MIT licence.

Twenty safe, offline, standard-library Python utilities. Each supports --help; none uses the network or credentials.

- [Task brief linter](task_brief_linter.py) — Lint a Doti task brief for goal, constraints, approval gate, and report format.
- [Routine schedule parser](routine_schedule_parser.py) — Show the next occurrences of a simple routine like 'weekdays 07:00' or 'mon,wed 18:30'.
- [Trial cost calculator](trial_cost_calculator.py) — Break-even math for Doti: documented starting price is $200/month plus tax (2026-12-25).
- [Inbox triage sorter](inbox_triage_sorter.py) — Sort a CSV of emails (sender,subject,deadline) by urgency keywords, to rehearse inbox rules.
- [Calendar slot finder](calendar_slot_finder.py) — Find free slots inside working hours from busy intervals given as HH:MM-HH:MM pairs.
- [Comparison matrix](comparison_matrix.py) — Weighted scoring for product options Doti researched. CSV: name,criterion columns scored 0-10.
- [Text length checker](text_length_checker.py) — Check a draft text to Doti for length and readability before sending.
- [Approval gate classifier](approval_gate_classifier.py) — Classify a proposed Doti action into free, gated, or never bands by keywords.
- [Memory note formatter](memory_note_formatter.py) — Format a memory-teaching text for Doti from preference, person, and forget fields.
- [Followup due](followup_due.py) — List follow-ups due from a CSV of task,delegated_date,followup_days.
- [Link inventory](link_inventory.py) — Extract and deduplicate URLs from a text file, e.g. a saved Doti report.
- [Form field inventory](form_field_inventory.py) — Check a form-preparation sheet (field=value lines) for blanks before Doti fills anything.
- [Routine conflict checker](routine_conflict_checker.py) — Check routine times (name HH:MM duration_min per line) for overlaps.
- [Report claim counter](report_claim_counter.py) — Count claims, links, and numbers in a Doti report to size your verification work.
- [Price watch log](price_watch_log.py) — Analyze a price-watch CSV (date,item,price) for drops toward a target.
- [Connection audit](connection_audit.py) — Audit a connection inventory CSV (service,connected_on,last_used) for stale links.
- [Prompt variable filler](prompt_variable_filler.py) — Fill [bracketed] variables in a prompt template from key=value arguments.
- [Message pack validator](message_pack_validator.py) — Validate a message pack file: each message needs a heading and a gate where external.
- [Flashcard maker](flashcard_maker.py) — Turn Q:/A: lines from a study plan into plain flashcards for Doti concepts.
- [Worksheet total](worksheet_total.py) — Total a numeric column in a worksheet CSV, e.g. minutes saved in a value log.
