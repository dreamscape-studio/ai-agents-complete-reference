# OpenClaw templates

[OpenClaw overview](../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins. Anything not confirmed from official/public sources is marked NOT VERIFIED.

Operator records for hosts, channels, skills, backups, models, schedules and incidents.

- [Gateway host record](host-record.md)
- [Install record](install-record.md)
- [Threat model worksheet](threat-model.md)
- [Credential register (no values)](credential-register.md)
- [Channel register](channel-register.md)
- [Channel allowlist table](allowlist-table.md)
- [Tool grant table](tool-grant-table.md)
- [Skill inventory](skill-inventory.md)
- [Plugin inventory](plugin-inventory.md)
- [Backup scope definition](backup-scope.md)
- [Backup and verification log](backup-log.md)
- [Restore drill report](restore-drill-report.md)
- [Update log](update-log.md)
- [Config snapshot note](config-snapshot-note.md)
- [Model routing table](model-routing-table.md)
- [Model provider decision note](model-decision-note.md)
- [Cost ceiling card](cost-ceiling-card.md)
- [Schedule table](schedule-table.md)
- [Watch rule card](watch-rule-card.md)
- [Standing rules card](standing-rules-card.md)
- [Approval request format](approval-request.md)
- [Incident note](incident-note.md)
- [Weekly operator review](weekly-operator-review.md)
- [Monthly value review](monthly-value-review.md)
- [Skill vetting report](skill-vetting-report.md)
- [Skill removal record](skill-removal-checklist-note.md)
- [Channel setup record](channel-setup-record.md)
- [Group rules notice](group-rules-notice.md)
- [Paired device register](paired-device-register.md)
- [Firewall rule justification](firewall-rule-justification.md)
- [Remote access decision](remote-access-decision.md)
- [Data path trace](data-path-trace.md)
- [Memory curation log](memory-curation-log.md)
- [Log review note](log-review-note.md)
- [Fallback model chain card](fallback-chain-card.md)
- [Multi-agent role table](multi-agent-role-table.md)
- [Decommissioning plan](decommissioning-plan.md)
- [Exit inventory](exit-inventory.md)
- [Household agent agreement](household-agreement.md)
- [Travel mode card](travel-mode-card.md)

## Expansion — 20 more (total 60)

Added 2026-12-25: 20 further original entries, each with when-to-use, inputs, steps, an approval gate, evidence of done, and limits marked NOT VERIFIED where unconfirmed.

- [Template: shell execution guardrails](templates-shell-command-guardrails.md) — Deciding which commands run freely, ask first, or never run.
- [Template: web search source rules](templates-web-search-source-rules.md) — Ranking sources the agent may trust for operator decisions.
- [Template: third-party skill vetting before install](templates-skill-install-vetting.md) — Reading a skill's code and permissions before it runs on your host.
- [Template: plugin permission review](templates-plugin-permission-review.md) — Checking what a plugin can read, write, and send.
- [Template: workspace memory file curation](templates-workspace-memory-curation.md) — Keeping memory files accurate, deduplicated, and reviewable.
- [Template: scheduled background operation](templates-scheduled-background-jobs.md) — Recurring checks that run through the gateway while you are away.
- [Template: iPhone or iPad pairing scope](templates-iphone-pairing.md) — Pairing a device for notifications or control with narrow scope.
- [Template: model provider sign-in and API keys](templates-model-provider-keys.md) — Choosing provider sign-in, api keys, or cli login reuse.
- [Template: local model routing for private tasks](templates-local-model-routing.md) — Running a local model for tasks that must not leave the host.
- [Template: Docker install path upkeep](templates-docker-install-path.md) — Running openclaw in docker with volumes and updates planned.
- [Template: Nix install path upkeep](templates-nix-install-path.md) — Reproducible installs and rollbacks through nix.
- [Template: npm install path upkeep](templates-npm-install-path.md) — Installing and updating through npm with version pinning.
- [Template: native installer path upkeep](templates-native-installer-path.md) — Using the native installer and keeping the host tidy.
- [Template: health checks and doctor triage](templates-health-check-doctor.md) — Interpreting doctor output before changing configuration.
- [Template: Telegram channel scope](templates-telegram-channel-scope.md) — Connecting telegram with an allowlist and group boundaries.
- [Template: WhatsApp channel scope](templates-whatsapp-channel-scope.md) — Connecting whatsapp without exposing your personal number to strangers.
- [Template: Discord channel scope](templates-discord-channel-scope.md) — Connecting discord servers with per-channel rules.
- [Template: Slack channel scope](templates-slack-channel-scope.md) — Connecting slack workspaces with channel-level boundaries.
- [Template: Signal channel scope](templates-signal-channel-scope.md) — Connecting signal with registered-number discipline.
- [Template: Matrix channel scope](templates-matrix-channel-scope.md) — Connecting matrix rooms with homeserver trust decided.
