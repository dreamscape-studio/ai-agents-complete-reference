# Simular Sai — scripts

[Simular Sai overview](../README.md) | [Repository home](../../../README.md)

> Unofficial community reference, checked 2026-12-25. 20 safe standard-library Python helpers: no network, no credentials, no destructive actions. Run any with `--help`.

- [credit_budget_calculator.py](credit_budget_calculator.py) — Convert Sai credits to USD and estimate days of use (50,000 credits = $50 on Pay as you go, checked 2026-12-25).
- [plan_cost_estimator.py](plan_cost_estimator.py) — Compare documented Sai plans against measured monthly usage (prices checked 2026-12-25; confirm at checkout).
- [routine_schedule_planner.py](routine_schedule_planner.py) — Print the next run dates for a Sai routine cadence.
- [task_brief_builder.py](task_brief_builder.py) — Build a Sai task brief in Markdown from fields.
- [approval_log_analyzer.py](approval_log_analyzer.py) — Summarise an approval log CSV (columns: decision,wait_minutes,action).
- [run_history_summarizer.py](run_history_summarizer.py) — Summarise a run-history CSV (columns: status,credits).
- [benchmark_score_interpreter.py](benchmark_score_interpreter.py) — Explain partial vs binary benchmark scores (e.g. vendor-reported OSWorld figures).
- [fleet_sizing_estimator.py](fleet_sizing_estimator.py) — Estimate parallel cloud machines needed for a batch (Pay as you go documents up to 5 at once).
- [cost_per_task_tracker.py](cost_per_task_tracker.py) — Total and average cost from a CSV (columns: task,cost_usd).
- [prompt_brief_linter.py](prompt_brief_linter.py) — Check a Sai brief text file for outcome, machine, source, destination, boundary and evidence.
- [artifact_inventory.py](artifact_inventory.py) — Inventory a folder of Sai artifacts (read-only listing with sizes).
- [csv_dedupe_preview.py](csv_dedupe_preview.py) — Preview duplicate keys in a CSV without modifying it.
- [rename_plan_preview.py](rename_plan_preview.py) — Preview a file rename plan (dry run only; renames nothing).
- [commitments_extractor.py](commitments_extractor.py) — Extract likely commitment lines (owner/date words) from a text file.
- [invoice_aging_summary.py](invoice_aging_summary.py) — Bucket unpaid invoices by age from a CSV (columns: invoice,amount,due_date).
- [lead_list_validator.py](lead_list_validator.py) — Validate a lead CSV for missing fields and email shape.
- [checklist_generator.py](checklist_generator.py) — Generate a Markdown checklist from a title and comma-separated items.
- [machine_assignment_planner.py](machine_assignment_planner.py) — Assign tasks round-robin to named machines, respecting trust-zone labels in a CSV (columns: task,zone).
- [approval_queue_triage.py](approval_queue_triage.py) — Sort an approval queue CSV by risk then age (columns: item,risk,age_hours).
- [credit_burn_forecaster.py](credit_burn_forecaster.py) — Forecast credit exhaustion from recent daily use.
