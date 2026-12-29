# Simular Sai — scripts

[Simular Sai overview](../README.md) | [Repository home](../../../README.md)

> Unofficial community reference, checked 2026-12-25. 20 safe standard-library Python helpers: no network, no credentials, no destructive actions. Run any with `--help`.

- [Credit budget calculator](credit_budget_calculator.py) — Convert Sai credits to USD and estimate days of use (50,000 credits = $50 on Pay as you go, checked 2026-12-25).
- [Plan cost estimator](plan_cost_estimator.py) — Compare documented Sai plans against measured monthly usage (prices checked 2026-12-25; confirm at checkout).
- [Routine schedule planner](routine_schedule_planner.py) — Print the next run dates for a Sai routine cadence.
- [Task brief builder](task_brief_builder.py) — Build a Sai task brief in Markdown from fields.
- [Approval log analyzer](approval_log_analyzer.py) — Summarise an approval log CSV (columns: decision,wait_minutes,action).
- [Run history summarizer](run_history_summarizer.py) — Summarise a run-history CSV (columns: status,credits).
- [Benchmark score interpreter](benchmark_score_interpreter.py) — Explain partial vs binary benchmark scores (e.g. vendor-reported OSWorld figures).
- [Fleet sizing estimator](fleet_sizing_estimator.py) — Estimate parallel cloud machines needed for a batch (Pay as you go documents up to 5 at once).
- [Cost per task tracker](cost_per_task_tracker.py) — Total and average cost from a CSV (columns: task,cost_usd).
- [Prompt brief linter](prompt_brief_linter.py) — Check a Sai brief text file for outcome, machine, source, destination, boundary and evidence.
- [Artifact inventory](artifact_inventory.py) — Inventory a folder of Sai artifacts (read-only listing with sizes).
- [Csv dedupe preview](csv_dedupe_preview.py) — Preview duplicate keys in a CSV without modifying it.
- [Rename plan preview](rename_plan_preview.py) — Preview a file rename plan (dry run only; renames nothing).
- [Commitments extractor](commitments_extractor.py) — Extract likely commitment lines (owner/date words) from a text file.
- [Invoice aging summary](invoice_aging_summary.py) — Bucket unpaid invoices by age from a CSV (columns: invoice,amount,due_date).
- [Lead list validator](lead_list_validator.py) — Validate a lead CSV for missing fields and email shape.
- [Checklist generator](checklist_generator.py) — Generate a Markdown checklist from a title and comma-separated items.
- [Machine assignment planner](machine_assignment_planner.py) — Assign tasks round-robin to named machines, respecting trust-zone labels in a CSV (columns: task,zone).
- [Approval queue triage](approval_queue_triage.py) — Sort an approval queue CSV by risk then age (columns: item,risk,age_hours).
- [Credit burn forecaster](credit_burn_forecaster.py) — Forecast credit exhaustion from recent daily use.
