# Gemini Spark scripts

[Gemini Spark reference](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Google. Gemini Spark was renamed Task / Tasks in Gemini according to Google's help page; this folder keeps the launch name for findability. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

20 safe, offline, standard-library Python utilities for preparing and reviewing Gemini Spark / Task work. Each supports `--help`.

- [task_brief_linter.py](task_brief_linter.py) — Check a Task brief for outcome, sources, boundary, and deliverable keywords
- [schedule_overlap_checker.py](schedule_overlap_checker.py) — Report overlaps between simple HH:MM-HH:MM schedule windows
- [inbox_triage_counter.py](inbox_triage_counter.py) — Count CSV rows by sender domain for newsletter declutter planning
- [calendar_conflict_finder.py](calendar_conflict_finder.py) — Find same-day overlapping events from a CSV of date,start,end,title
- [expense_receipt_totaller.py](expense_receipt_totaller.py) — Total a CSV of date,vendor,amount receipts by vendor
- [price_watch_threshold.py](price_watch_threshold.py) — Say whether a seen price is at or under a watch threshold
- [checklist_scorer.py](checklist_scorer.py) — Score a markdown checklist of - [x] and - [ ] items
- [prompt_variable_filler.py](prompt_variable_filler.py) — Fill {name} variables in a prompt template from key=value pairs
- [markdown_table_builder.py](markdown_table_builder.py) — Build a markdown table from comma-separated rows
- [deadline_countdown.py](deadline_countdown.py) — Days from today (or --from) to a deadline date
- [meeting_brief_skeleton.py](meeting_brief_skeleton.py) — Print a meeting brief skeleton from title, attendees, and goal
- [file_inventory_lister.py](file_inventory_lister.py) — List files under a folder with sizes, read-only
- [subscription_monthly_total.py](subscription_monthly_total.py) — Total monthly cost from name,monthly rows and flag renewals
- [task_capacity_planner.py](task_capacity_planner.py) — Check planned concurrent tasks against the 15-task cap
- [approval_boundary_checker.py](approval_boundary_checker.py) — Flag brief text that mentions sending, buying, deleting, or sharing without an approval word
- [source_list_deduper.py](source_list_deduper.py) — Deduplicate a list of source URLs while keeping order
- [digest_word_budget.py](digest_word_budget.py) — Trim a digest text file to a word budget at sentence boundaries
- [skill_frontmatter_validator.py](skill_frontmatter_validator.py) — Validate a SKILL.md has a title and Purpose section
- [region_eligibility_note.py](region_eligibility_note.py) — Print eligibility notes for a named country against the documented exclusion list
- [run_log_summariser.py](run_log_summariser.py) — Summarise a task run log counting OK, ASK, and FAIL lines
