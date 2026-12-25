# Hark Pro — scripts

> Unofficial community reference, checked 2026-12-25. Not affiliated with Hark Pro or its maker. Vendor claims are documented claims, not independent proof. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Confirm prices and availability on official pages before paying.

Safe stdlib-only Python helpers for Hark Pro users: approval checks, totals, deadlines, logs and audits. No network, no credentials, no destructive actions. Run any script with --help.

- [approval_gate_check.py](approval_gate_check.py) — Check a proposed Hark action against your standing approval rules.
- [cart_total_checker.py](cart_total_checker.py) — Reconcile a Handoff checkout rehearsal total against line items.
- [cancellation_deadline.py](cancellation_deadline.py) — Compute hours left before a booking free-cancellation deadline.
- [panel_spec_lint.py](panel_spec_lint.py) — Lint a Panel spec file for honesty fields (source, freshness, stale state).
- [project_brief_validator.py](project_brief_validator.py) — Validate a Hark Project brief contains goal, budget, approver and close-out.
- [memory_export_dedupe.py](memory_export_dedupe.py) — Deduplicate exported memory facts and flag inferred items for review.
- [suggestion_triage.py](suggestion_triage.py) — Triage exported Action Button suggestions by consequence keywords.
- [handoff_task_packet.py](handoff_task_packet.py) — Build a bounded Handoff task packet from command-line fields.
- [receipt_ledger.py](receipt_ledger.py) — Summarise a CSV receipt ledger of Hark-approved purchases by month.
- [tier_cost_compare.py](tier_cost_compare.py) — Compare Hark tier costs over a horizon using dated published prices.
- [timezone_window.py](timezone_window.py) — Show a booking time window in two timezones to prevent date errors.
- [date_window_planner.py](date_window_planner.py) — List candidate dates in a flexible travel window with weekdays.
- [checklist_progress.py](checklist_progress.py) — Report completion of a markdown checklist file.
- [markdown_link_audit.py](markdown_link_audit.py) — Audit relative markdown links in a folder tree (local files only).
- [duplicate_prompt_finder.py](duplicate_prompt_finder.py) — Find near-duplicate prompts in a folder by word overlap.
- [expense_csv_summary.py](expense_csv_summary.py) — Summarise expenses CSV by category with approval flags.
- [refund_window_tracker.py](refund_window_tracker.py) — Track refund claims CSV and flag overdue promised dates.
- [quiet_hours_check.py](quiet_hours_check.py) — Check whether a time falls inside quiet hours for proactive suggestions.
- [evidence_bundle_manifest.py](evidence_bundle_manifest.py) — Create a SHA-256 manifest of local evidence files (confirmations, receipts).
- [usage_log_summary.py](usage_log_summary.py) — Summarise a Hark usage log CSV to inform free/Pro2/Pro3 decisions.

[Back to Hark Pro overview](../README.md)
