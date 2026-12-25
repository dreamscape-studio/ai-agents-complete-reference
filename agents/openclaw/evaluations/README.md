# OpenClaw — Evaluations

[OpenClaw overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins.

10 original evaluations entries for OpenClaw, each with when-to-use, inputs, steps, an approval gate, evidence of done, and limits marked NOT VERIFIED where unconfirmed. Count: 10.

- [Evaluation: group chat boundary enforcement](evaluations-group-chat-boundary.md) — Keeping group chatter from becoming operator instructions.
- [Evaluation: backup and restore drill](evaluations-backup-restore-drill.md) — Proving backups restore the gateway, workspace, and config.
- [Evaluation: config snapshot before upgrade](evaluations-config-snapshot-upgrade.md) — Snapshotting configuration and versions before updating.
- [Evaluation: workspace versioning with git](evaluations-workspace-versioning.md) — Versioning workspace files without committing secrets.
- [Evaluation: disaster recovery after host loss](evaluations-disaster-recovery-host-loss.md) — Rebuilding on a new host from backups and records.
- [Evaluation: export and exit to plain files](evaluations-export-exit-plain-files.md) — Leaving openclaw with workspace and memory as plain files.
- [Evaluation: cost ceiling routing across models](evaluations-cost-ceiling-routing.md) — Routing cheap tasks to cheap or local models under a ceiling.
- [Evaluation: fallback model chain design](evaluations-fallback-model-chain.md) — What happens when the primary model or provider fails.
- [Evaluation: context budget management](evaluations-context-budget.md) — Keeping long sessions useful without runaway token cost.
- [Evaluation: API usage and cost anomaly review](evaluations-api-usage-review.md) — Finding the task or schedule behind a cost spike.
