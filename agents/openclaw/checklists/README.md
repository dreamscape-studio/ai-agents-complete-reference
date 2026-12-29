# OpenClaw checklists

[OpenClaw overview](../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins. Anything not confirmed from official/public sources is marked NOT VERIFIED.

Operator checklists for installs, channels, skills, updates, backups and incidents.

- [Before first install](before-first-install.md)
- [Hardening baseline](hardening-baseline.md)
- [Before connecting a channel](before-connecting-channel.md)
- [Before installing a skill](before-installing-skill.md)
- [Before updating](before-updating.md)
- [After updating](after-updating.md)
- [Weekly operator review](weekly-operator.md)
- [Monthly operator review](monthly-operator.md)
- [Backup verification](backup-verification.md)
- [Incident first hour](incident-first-hour.md)
- [Travel readiness](travel-readiness.md)
- [New household member access](new-household-member.md)
- [Model change](model-change.md)
- [Skill update review](skill-update.md)
- [Decommissioning](decommissioning.md)
- [Quarterly access audit](quarterly-access-audit.md)

## Expansion — 10 more (total 26)

Added 2026-12-25: 10 further original entries, each with when-to-use, inputs, steps, an approval gate, evidence of done, and limits marked NOT VERIFIED where unconfirmed.

- [Checklist: iMessage channel considerations — OpenClaw](checklists-imessage-considerations.md) — Weighing imessage access against apple account risk.
- [Checklist: channel allowlist design — OpenClaw](checklists-channel-allowlist-design.md) — Deciding who may instruct the agent on each channel.
- [Checklist: group chat boundary enforcement — OpenClaw](checklists-group-chat-boundary.md) — Keeping group chatter from becoming operator instructions.
- [Checklist: backup and restore drill — OpenClaw](checklists-backup-restore-drill.md) — Proving backups restore the gateway, workspace, and config.
- [Checklist: config snapshot before upgrade — OpenClaw](checklists-config-snapshot-upgrade.md) — Snapshotting configuration and versions before updating.
- [Checklist: workspace versioning with git — OpenClaw](checklists-workspace-versioning.md) — Versioning workspace files without committing secrets.
- [Checklist: disaster recovery after host loss — OpenClaw](checklists-disaster-recovery-host-loss.md) — Rebuilding on a new host from backups and records.
- [Checklist: export and exit to plain files — OpenClaw](checklists-export-exit-plain-files.md) — Leaving openclaw with workspace and memory as plain files.
- [Checklist: cost ceiling routing across models — OpenClaw](checklists-cost-ceiling-routing.md) — Routing cheap tasks to cheap or local models under a ceiling.
- [Checklist: fallback model chain design — OpenClaw](checklists-fallback-model-chain.md) — What happens when the primary model or provider fails.
