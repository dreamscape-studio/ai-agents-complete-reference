# rabbit OS3 — scripts

[rabbit OS3 reference](../README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../sources.md).

Twenty safe, offline, standard-library Python utilities. Each supports `--help`; none uses the network or deletes anything.

- [Machine register check](machine_register_check.py) — """Validate a connected-computer register CSV (nickname,owner,os,scope,revocation,last_audit).
- [Folder scope lint](folder_scope_lint.py) — """Lint a task brief for machine, folder, approval gate and backup mentions.
- [Command risk scan](command_risk_scan.py) — """Classify proposed terminal commands by risk verbs; never executes them.
- [Approval request check](approval_request_check.py) — """Check an approval request contains action, recipient, total, timing, terms and evidence.
- [Cost ledger](cost_ledger.py) — """Sum an OS3 cost ledger CSV (category,amount) against a monthly ceiling.
- [Phone minute planner](phone_minute_planner.py) — """Plan routine OS3 phone calls inside weekly plan minutes and the 15-minute cap.
- [Allowance pacing](allowance_pacing.py) — """Distribute weighted tasks across allowance-week days, keeping a reserve.
- [Taught task card check](taught_task_card_check.py) — """Check a taught-task card has example, rule, exceptions, must-nots and checkpoints.
- [Memory correction log](memory_correction_log.py) — """Summarise a memory-correction CSV (date,item,action) with deletion count.
- [Injection flag scan](injection_flag_scan.py) — """Flag lines in read material that try to instruct an agent; read-only.
- [Secret pattern scan](secret_pattern_scan.py) — """Report likely secret locations by line and type only; never prints values.
- [Markdown link check](markdown_link_check.py) — """Check relative Markdown links under a directory resolve to files.
- [Evidence pack manifest](evidence_pack_manifest.py) — """Hash files in an evidence folder into a manifest (read-only).
- [Duplicate file finder](duplicate_file_finder.py) — """Report duplicate files by hash in a folder; deletes nothing.
- [Backup freshness](backup_freshness.py) — """Check whether a backup path is newer than a given age in days.
- [Revocation due](revocation_due.py) — """List connections whose last audit is older than N days (CSV: name,last_checked).
- [R1 spec check](r1_spec_check.py) — """Check an r1 program spec names one job, inputs, external actions and exit path.
- [Weekly trust score](weekly_trust_score.py) — """Compute a weekly trust score and widen/hold/narrow decision.
- [Channel map check](channel_map_check.py) — """Check a channel map CSV (surface,purpose,approvals,fallback) has a fallback.
- [Exit readiness check](exit_readiness_check.py) — """Score an exit-readiness checklist file by checked items.
