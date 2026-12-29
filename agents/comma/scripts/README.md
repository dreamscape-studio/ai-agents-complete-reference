# Comma Scripts

[Comma overview](../README.md) | [Sources](../sources.md)

20 safe, standard-library-only Python utilities for working lean with Comma: credit and pool forecasting, task-board and register audits, Loop/evidence validation, approval and channel policy, self-host checks by key name (never secret values), and exit-export inventory. No network access. Run any script with `--help`.

- [Approval gate checker](approval_gate_checker.py) - Decide whether an action may proceed or must pause at needs-review.
- [Briefing dedupe](briefing_dedupe.py) - Deduplicate briefing lines so a proactive brief stops repeating itself.
- [Byok ledger summary](byok_ledger_summary.py) - Summarise a bring-your-own-key spend ledger CSV.
- [Channel approval policy](channel_approval_policy.py) - Decide which surface may approve an action of a given stakes level.
- [Connection register audit](connection_register_audit.py) - Audit a connected-accounts register CSV.
- [Credit estimator](credit_estimator.py) - Estimate Comma credit burn and expiry risk.
- [Docker compose env check](docker_compose_env_check.py) - Check a self-host compose/env setup by key names only, never printing secret values.
- [Evidence pack checker](evidence_pack_checker.py) - Check an evidence pack text contains confirmation, total, terms and link.
- [Exit export inventory](exit_export_inventory.py) - Inventory an export directory with sizes and SHA-256 hashes.
- [Loop spec validator](loop_spec_validator.py) - Validate a Loop specification text file.
- [Markdown link checker](markdown_link_checker.py) - Check relative markdown links in a directory tree.
- [Meeting actions extract](meeting_actions_extract.py) - Extract owner/action/date lines from meeting notes.
- [Memory claims diff](memory_claims_diff.py) - Diff two memory-claim lists to see what the agent newly believes about you.
- [Model routing planner](model_routing_planner.py) - Assign model tiers to tasks by judgement level.
- [Prompt placeholder lint](prompt_placeholder_lint.py) - Lint prompt files for unfilled bracket placeholders.
- [Provider app register check](provider_app_register_check.py) - Check a provider-app register for forgotten apps registered in your name.
- [Task board audit](task_board_audit.py) - Audit a CSV export of a Comma-style task board.
- [Team pool forecast](team_pool_forecast.py) - Forecast a shared team credit pool exhaustion date.
- [Timezone deadline echo](timezone_deadline_echo.py) - Echo a deadline in multiple timezones to prevent right-hour-wrong-zone errors.
- [Workspace separation audit](workspace_separation_audit.py) - Flag personal items sitting in a team workspace CSV.

---
Original material for this reference under the repository MIT licence. Comma itself is documented as AGPL-3.0; do not copy its code or text into MIT material. Exact UI labels, quotas and channel parity beyond the overview pages: NOT VERIFIED - check official Comma docs before relying on them.
