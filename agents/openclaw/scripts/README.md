# OpenClaw scripts

[OpenClaw overview](../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins. Anything not confirmed from official/public sources is marked NOT VERIFIED.

Safe, read-only-by-default Python utilities (standard library only, each with --help). They audit config patterns, manifests, logs, registers and permissions without handling credential values or executing skill code. Run with `python3 <script> --help` first.

- [config_audit.py — Audit a config file for risky settings without printing secret values.](config_audit.py)
- [backup_manifest.py — Generate a backup manifest: relative path, size and SHA-256 per file.](backup_manifest.py)
- [verify_manifest.py — Verify files against a manifest produced by backup_manifest.py.](verify_manifest.py)
- [log_summariser.py — Summarise a log file: level counts, date range, top error signatures.](log_summariser.py)
- [workspace_inventory.py — Inventory a workspace: file counts and sizes by extension, largest files.](workspace_inventory.py)
- [memory_file_stats.py — Report on Markdown memory files: words, headings, oldest and newest.](memory_file_stats.py)
- [schedule_overlap_checker.py — Check a schedule CSV for overlapping jobs.](schedule_overlap_checker.py)
- [channel_register_check.py — Validate a channel register CSV.](channel_register_check.py)
- [model_cost_estimator.py — Estimate monthly model cost from usage assumptions you supply.](model_cost_estimator.py)
- [routing_table_validator.py — Validate a model routing CSV.](routing_table_validator.py)
- [skill_inventory.py — Inventory skills under a directory by reading SKILL.md front matter.](skill_inventory.py)
- [skill_risk_scan.py — Scan a skill directory for risky code patterns without executing it.](skill_risk_scan.py)
- [config_diff_summary.py — Summarise differences between two JSON config files by key path only.](config_diff_summary.py)
- [backup_age_checker.py — Check the age of the newest file in a backup directory.](backup_age_checker.py)
- [disk_usage_report.py — Report disk usage by top-level folder under a directory.](disk_usage_report.py)
- [markdown_link_checker.py — Check relative Markdown links under a directory resolve to real files.](markdown_link_checker.py)
- [duplicate_file_finder.py — Find duplicate files by content hash under a directory.](duplicate_file_finder.py)
- [permission_audit.py — Audit file permissions under a directory.](permission_audit.py)
- [listening_socket_review.py — Review saved listening-socket output for broad exposure.](listening_socket_review.py)
- [incident_timeline_builder.py — Build a sorted incident timeline from a CSV of timestamp,event rows.](incident_timeline_builder.py)
