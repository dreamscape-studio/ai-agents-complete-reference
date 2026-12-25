# OpenAI dots — scripts

[OpenAI dots reference](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with OpenAI.

Twenty safe, offline, standard-library-only Python utilities for delegating to an OpenAI dot. Each supports --help and performs a real local function; none uses the network, credentials, or destructive actions.

- [Lint Custom Rules text for missing approval gates](rule_linter.py) — Checks whether rules mention sending, spending, deleting, and sharing gates.
- [Validate a delegation brief has all required sections](brief_validator.py) — Checks outcome, sources, scope, approval, evidence, and stop condition headings.
- [Summarise an approval log CSV by action and decision](approval_log_summary.py) — Counts approved, rejected, and pending rows per action type.
- [Compare dated ChatGPT plan prices you enter](plan_cost_compare.py) — Annualises monthly and annual-billing seat prices for a team size.
- [Plan recurring watch times without collisions](schedule_planner.py) — Lists watch names with interval hours and flags identical start hours.
- [Generate a markdown checklist from items](checklist_generator.py) — Turns comma-separated items into checkbox lines with a title.
- [Audit a connected-app inventory CSV](app_inventory_audit.py) — Flags write/send permissions and stale review dates you supply.
- [Filter an exported activity log by keyword](activity_log_filter.py) — Prints lines containing a keyword, case-insensitive, with line numbers.
- [Build a delegation prompt from parts](prompt_builder.py) — Assembles outcome, sources, approval line, and evidence into one prompt.
- [Age open commitments from a CSV by due date](commitment_age.py) — Lists commitments due within N days of a reference date you supply.
- [Calculate a price-match refund amount](price_drop_calc.py) — Difference between paid and current price, with policy window check.
- [Calculate a bill increase percentage](bill_change_calc.py) — Old versus new amount with threshold flag.
- [Audit time saved versus review time](time_saved_audit.py) — Net minutes per workflow from runs, minutes saved, and review minutes.
- [Build an evidence table skeleton](evidence_table_builder.py) — Markdown table with claim, source, date, confidence columns for N claims.
- [Diff two Custom Rules files line by line](rule_change_diff.py) — Unified diff of old and new rules so changes need explicit approval.
- [Validate a recurring watch specification](watch_spec_validator.py) — Checks trigger, schedule, silence rule, report format, review date present.
- [Scan a draft for patterns that need approval before sharing](sensitive_data_scan.py) — Flags email addresses, phone-like numbers, and money amounts in a draft.
- [Track deeper-work allowance use from daily counts](allowance_tracker.py) — Totals and average of daily counts you enter; limits are not published.
- [Generate a meeting brief skeleton](meeting_brief_skeleton.py) — Attendees, purpose, decisions, actions, and questions sections.
- [Check reset readiness answers before deleting a dot](reset_readiness_check.py) — Asks via flags whether results saved, tasks listed, and consequences understood.
