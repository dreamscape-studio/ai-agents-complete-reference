# Doti scripts

[Doti overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Doti or
> Wordbricks, Inc. 20 items, original writing under the repository MIT licence.

Twenty safe, offline, standard-library Python utilities. Each supports --help; none uses the network or credentials.

- [task_brief_linter.py](task_brief_linter.py) — Lint a Doti task brief for goal, constraints, approval gate, and report format.
- [routine_schedule_parser.py](routine_schedule_parser.py) — Show the next occurrences of a simple routine like 'weekdays 07:00' or 'mon,wed 18:30'.
- [trial_cost_calculator.py](trial_cost_calculator.py) — Break-even math for Doti: documented starting price is $200/month plus tax (2026-12-25).
- [inbox_triage_sorter.py](inbox_triage_sorter.py) — Sort a CSV of emails (sender,subject,deadline) by urgency keywords, to rehearse inbox rules.
- [calendar_slot_finder.py](calendar_slot_finder.py) — Find free slots inside working hours from busy intervals given as HH:MM-HH:MM pairs.
- [comparison_matrix.py](comparison_matrix.py) — Weighted scoring for product options Doti researched. CSV: name,criterion columns scored 0-10.
- [text_length_checker.py](text_length_checker.py) — Check a draft text to Doti for length and readability before sending.
- [approval_gate_classifier.py](approval_gate_classifier.py) — Classify a proposed Doti action into free, gated, or never bands by keywords.
- [memory_note_formatter.py](memory_note_formatter.py) — Format a memory-teaching text for Doti from preference, person, and forget fields.
- [followup_due.py](followup_due.py) — List follow-ups due from a CSV of task,delegated_date,followup_days.
- [link_inventory.py](link_inventory.py) — Extract and deduplicate URLs from a text file, e.g. a saved Doti report.
- [form_field_inventory.py](form_field_inventory.py) — Check a form-preparation sheet (field=value lines) for blanks before Doti fills anything.
- [routine_conflict_checker.py](routine_conflict_checker.py) — Check routine times (name HH:MM duration_min per line) for overlaps.
- [report_claim_counter.py](report_claim_counter.py) — Count claims, links, and numbers in a Doti report to size your verification work.
- [price_watch_log.py](price_watch_log.py) — Analyze a price-watch CSV (date,item,price) for drops toward a target.
- [connection_audit.py](connection_audit.py) — Audit a connection inventory CSV (service,connected_on,last_used) for stale links.
- [prompt_variable_filler.py](prompt_variable_filler.py) — Fill [bracketed] variables in a prompt template from key=value arguments.
- [message_pack_validator.py](message_pack_validator.py) — Validate a message pack file: each message needs a heading and a gate where external.
- [flashcard_maker.py](flashcard_maker.py) — Turn Q:/A: lines from a study plan into plain flashcards for Doti concepts.
- [worksheet_total.py](worksheet_total.py) — Total a numeric column in a worksheet CSV, e.g. minutes saved in a value log.
