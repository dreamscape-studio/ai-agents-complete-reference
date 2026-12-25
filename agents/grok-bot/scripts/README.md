# Grok Bot scripts

[Grok Bot overview](../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Grok Bot or its maker. Official sources win on conflict. Unconfirmed items are marked NOT VERIFIED.

Safe standard-library Python helpers. Each runs locally, touches no network, sends nothing, and supports --help. They support Grok Bot bookkeeping: usage-pool planning, tier costs, approval and grant logs, login registers, routine specs, and evidence checks.

Content items in this category: 20 (this index is not counted).

- [usage_pool_planner.py](usage_pool_planner.py) — Plan Bot work against a shared weekly usage pool (units are your own estimates).
- [tier_cost_calculator.py](tier_cost_calculator.py) — Compare documented Grok Bot tiers (snapshot 2026-12-25; confirm before paying).
- [approval_log_analyzer.py](approval_log_analyzer.py) — Analyse a CSV approval log: date,bot,action,decision (allow-once/allow-always/deny).
- [bot_roster_validator.py](bot_roster_validator.py) — Validate a JSON Bot roster: [{"name":..,"job":..,"exclusions":..,"owner":..}].
- [login_register_checker.py](login_register_checker.py) — Check a CSV login register: account,why,bots,revoke,last_checked (YYYY-MM-DD).
- [routine_schedule_checker.py](routine_schedule_checker.py) — Check JSON routines: [{"name":..,"bot":..,"per_week":n,"units_each":n,"read":true}].
- [checklist_generator.py](checklist_generator.py) — Print a Grok Bot safety checklist for a chosen moment.
- [markdown_link_checker.py](markdown_link_checker.py) — Check relative Markdown links under a directory resolve to real files.
- [prompt_brief_builder.py](prompt_brief_builder.py) — Build a complete delegation brief for a named Bot from command-line fields.
- [scope_card_generator.py](scope_card_generator.py) — Generate a Bot scope card in Markdown.
- [deadline_register.py](deadline_register.py) — List upcoming deadlines from CSV: item,date,owner,source.
- [invoice_chase_planner.py](invoice_chase_planner.py) — Plan invoice chases from CSV: invoice,client,amount,due,paid. Drafts only; sends nothing.
- [spreadsheet_reconciler.py](spreadsheet_reconciler.py) — Reconcile two CSVs: row counts and numeric column totals before/after cleanup.
- [file_inventory.py](file_inventory.py) — Inventory a folder tree: file count, sizes, and duplicate content hashes. Read-only.
- [export_inventory_checker.py](export_inventory_checker.py) — Check that exported files listed in a text file (one path per line) exist and are non-empty.
- [message_draft_linter.py](message_draft_linter.py) — Lint a draft message for placeholders and risky promises before a Bot sends it.
- [usage_review_scorer.py](usage_review_scorer.py) — Score Bots from CSV: bot,tasks,used_outputs,minutes_saved,units. Flags cut candidates.
- [grant_review_reminder.py](grant_review_reminder.py) — Flag old allow-always grants from CSV: grant,given,context.
- [routine_spec_validator.py](routine_spec_validator.py) — Validate a routine spec Markdown file contains the required sections.
- [standup_summary_builder.py](standup_summary_builder.py) — Build a weekly Bot standup summary from JSON logs.
