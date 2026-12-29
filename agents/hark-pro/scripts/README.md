# Hark Pro — scripts

> Unofficial community reference, checked 2026-12-25. Not affiliated with Hark Pro or its maker. Vendor claims are documented claims, not independent proof. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Confirm prices and availability on official pages before paying.

Safe stdlib-only Python helpers for Hark Pro users: approval checks, totals, deadlines, logs and audits. No network, no credentials, no destructive actions. Run any script with --help.

- [Approval gate check](approval_gate_check.py) — Check a proposed Hark action against your standing approval rules.
- [Cart total checker](cart_total_checker.py) — Reconcile a Handoff checkout rehearsal total against line items.
- [Cancellation deadline](cancellation_deadline.py) — Compute hours left before a booking free-cancellation deadline.
- [Panel spec lint](panel_spec_lint.py) — Lint a Panel spec file for honesty fields (source, freshness, stale state).
- [Project brief validator](project_brief_validator.py) — Validate a Hark Project brief contains goal, budget, approver and close-out.
- [Memory export dedupe](memory_export_dedupe.py) — Deduplicate exported memory facts and flag inferred items for review.
- [Suggestion triage](suggestion_triage.py) — Triage exported Action Button suggestions by consequence keywords.
- [Handoff task packet](handoff_task_packet.py) — Build a bounded Handoff task packet from command-line fields.
- [Receipt ledger](receipt_ledger.py) — Summarise a CSV receipt ledger of Hark-approved purchases by month.
- [Tier cost compare](tier_cost_compare.py) — Compare Hark tier costs over a horizon using dated published prices.
- [Timezone window](timezone_window.py) — Show a booking time window in two timezones to prevent date errors.
- [Date window planner](date_window_planner.py) — List candidate dates in a flexible travel window with weekdays.
- [Checklist progress](checklist_progress.py) — Report completion of a markdown checklist file.
- [Markdown link audit](markdown_link_audit.py) — Audit relative markdown links in a folder tree (local files only).
- [Duplicate prompt finder](duplicate_prompt_finder.py) — Find near-duplicate prompts in a folder by word overlap.
- [Expense csv summary](expense_csv_summary.py) — Summarise expenses CSV by category with approval flags.
- [Refund window tracker](refund_window_tracker.py) — Track refund claims CSV and flag overdue promised dates.
- [Quiet hours check](quiet_hours_check.py) — Check whether a time falls inside quiet hours for proactive suggestions.
- [Evidence bundle manifest](evidence_bundle_manifest.py) — Create a SHA-256 manifest of local evidence files (confirmations, receipts).
- [Usage log summary](usage_log_summary.py) — Summarise a Hark usage log CSV to inform free/Pro2/Pro3 decisions.

[Back to Hark Pro overview](../README.md)
