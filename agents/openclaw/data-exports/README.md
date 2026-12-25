# OpenClaw — Data Exports

[OpenClaw overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins.

8 original data exports entries for OpenClaw, each with when-to-use, inputs, steps, an approval gate, evidence of done, and limits marked NOT VERIFIED where unconfirmed. Count: 8.

- [Data export guide: config snapshot before upgrade](data-exports-config-snapshot-upgrade.md) — Snapshotting configuration and versions before updating.
- [Data export guide: workspace versioning with git](data-exports-workspace-versioning.md) — Versioning workspace files without committing secrets.
- [Data export guide: disaster recovery after host loss](data-exports-disaster-recovery-host-loss.md) — Rebuilding on a new host from backups and records.
- [Data export guide: export and exit to plain files](data-exports-export-exit-plain-files.md) — Leaving openclaw with workspace and memory as plain files.
- [Data export guide: cost ceiling routing across models](data-exports-cost-ceiling-routing.md) — Routing cheap tasks to cheap or local models under a ceiling.
- [Data export guide: fallback model chain design](data-exports-fallback-model-chain.md) — What happens when the primary model or provider fails.
- [Data export guide: context budget management](data-exports-context-budget.md) — Keeping long sessions useful without runaway token cost.
- [Data export guide: API usage and cost anomaly review](data-exports-api-usage-review.md) — Finding the task or schedule behind a cost spike.
