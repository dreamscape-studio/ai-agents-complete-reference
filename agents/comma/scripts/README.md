# Comma Scripts

[Comma overview](../README.md) | [Sources](../sources.md)

20 safe, standard-library-only Python utilities for working lean with Comma: credit and pool forecasting, task-board and register audits, Loop/evidence validation, approval and channel policy, self-host checks by key name (never secret values), and exit-export inventory. No network access. Run any script with `--help`.

- [approval_gate_checker.py](approval_gate_checker.py) - Decide whether an action may proceed or must pause at needs-review.
- [briefing_dedupe.py](briefing_dedupe.py) - Deduplicate briefing lines so a proactive brief stops repeating itself.
- [byok_ledger_summary.py](byok_ledger_summary.py) - Summarise a bring-your-own-key spend ledger CSV.
- [channel_approval_policy.py](channel_approval_policy.py) - Decide which surface may approve an action of a given stakes level.
- [connection_register_audit.py](connection_register_audit.py) - Audit a connected-accounts register CSV.
- [credit_estimator.py](credit_estimator.py) - Estimate Comma credit burn and expiry risk.
- [docker_compose_env_check.py](docker_compose_env_check.py) - Check a self-host compose/env setup by key names only, never printing secret values.
- [evidence_pack_checker.py](evidence_pack_checker.py) - Check an evidence pack text contains confirmation, total, terms and link.
- [exit_export_inventory.py](exit_export_inventory.py) - Inventory an export directory with sizes and SHA-256 hashes.
- [loop_spec_validator.py](loop_spec_validator.py) - Validate a Loop specification text file.
- [markdown_link_checker.py](markdown_link_checker.py) - Check relative markdown links in a directory tree.
- [meeting_actions_extract.py](meeting_actions_extract.py) - Extract owner/action/date lines from meeting notes.
- [memory_claims_diff.py](memory_claims_diff.py) - Diff two memory-claim lists to see what the agent newly believes about you.
- [model_routing_planner.py](model_routing_planner.py) - Assign model tiers to tasks by judgement level.
- [prompt_placeholder_lint.py](prompt_placeholder_lint.py) - Lint prompt files for unfilled bracket placeholders.
- [provider_app_register_check.py](provider_app_register_check.py) - Check a provider-app register for forgotten apps registered in your name.
- [task_board_audit.py](task_board_audit.py) - Audit a CSV export of a Comma-style task board.
- [team_pool_forecast.py](team_pool_forecast.py) - Forecast a shared team credit pool exhaustion date.
- [timezone_deadline_echo.py](timezone_deadline_echo.py) - Echo a deadline in multiple timezones to prevent right-hour-wrong-zone errors.
- [workspace_separation_audit.py](workspace_separation_audit.py) - Flag personal items sitting in a team workspace CSV.

---
Original material for this reference under the repository MIT licence. Comma itself is documented as AGPL-3.0; do not copy its code or text into MIT material. Exact UI labels, quotas and channel parity beyond the overview pages: NOT VERIFIED - check official Comma docs before relying on them.
