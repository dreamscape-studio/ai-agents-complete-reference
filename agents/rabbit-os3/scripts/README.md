# rabbit OS3 — scripts

[rabbit OS3 reference](../README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../sources.md).

Twenty safe, offline, standard-library Python utilities. Each supports `--help`; none uses the network or deletes anything.

- [machine_register_check.py](machine_register_check.py) — """Validate a connected-computer register CSV (nickname,owner,os,scope,revocation,last_audit).
- [folder_scope_lint.py](folder_scope_lint.py) — """Lint a task brief for machine, folder, approval gate and backup mentions.
- [command_risk_scan.py](command_risk_scan.py) — """Classify proposed terminal commands by risk verbs; never executes them.
- [approval_request_check.py](approval_request_check.py) — """Check an approval request contains action, recipient, total, timing, terms and evidence.
- [cost_ledger.py](cost_ledger.py) — """Sum an OS3 cost ledger CSV (category,amount) against a monthly ceiling.
- [phone_minute_planner.py](phone_minute_planner.py) — """Plan routine OS3 phone calls inside weekly plan minutes and the 15-minute cap.
- [allowance_pacing.py](allowance_pacing.py) — """Distribute weighted tasks across allowance-week days, keeping a reserve.
- [taught_task_card_check.py](taught_task_card_check.py) — """Check a taught-task card has example, rule, exceptions, must-nots and checkpoints.
- [memory_correction_log.py](memory_correction_log.py) — """Summarise a memory-correction CSV (date,item,action) with deletion count.
- [injection_flag_scan.py](injection_flag_scan.py) — """Flag lines in read material that try to instruct an agent; read-only.
- [secret_pattern_scan.py](secret_pattern_scan.py) — """Report likely secret locations by line and type only; never prints values.
- [markdown_link_check.py](markdown_link_check.py) — """Check relative Markdown links under a directory resolve to files.
- [evidence_pack_manifest.py](evidence_pack_manifest.py) — """Hash files in an evidence folder into a manifest (read-only).
- [duplicate_file_finder.py](duplicate_file_finder.py) — """Report duplicate files by hash in a folder; deletes nothing.
- [backup_freshness.py](backup_freshness.py) — """Check whether a backup path is newer than a given age in days.
- [revocation_due.py](revocation_due.py) — """List connections whose last audit is older than N days (CSV: name,last_checked).
- [r1_spec_check.py](r1_spec_check.py) — """Check an r1 program spec names one job, inputs, external actions and exit path.
- [weekly_trust_score.py](weekly_trust_score.py) — """Compute a weekly trust score and widen/hold/narrow decision.
- [channel_map_check.py](channel_map_check.py) — """Check a channel map CSV (surface,purpose,approvals,fallback) has a fallback.
- [exit_readiness_check.py](exit_readiness_check.py) — """Score an exit-readiness checklist file by checked items.
