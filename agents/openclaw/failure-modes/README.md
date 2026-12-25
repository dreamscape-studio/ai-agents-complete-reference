# OpenClaw — Failure Modes

[OpenClaw overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins.

10 original failure modes entries for OpenClaw, each with when-to-use, inputs, steps, an approval gate, evidence of done, and limits marked NOT VERIFIED where unconfirmed. Count: 10.

- [Failure mode: Docker install path upkeep](failure-modes-docker-install-path.md) — Running openclaw in docker with volumes and updates planned.
- [Failure mode: Nix install path upkeep](failure-modes-nix-install-path.md) — Reproducible installs and rollbacks through nix.
- [Failure mode: npm install path upkeep](failure-modes-npm-install-path.md) — Installing and updating through npm with version pinning.
- [Failure mode: native installer path upkeep](failure-modes-native-installer-path.md) — Using the native installer and keeping the host tidy.
- [Failure mode: health checks and doctor triage](failure-modes-health-check-doctor.md) — Interpreting doctor output before changing configuration.
- [Failure mode: Telegram channel scope](failure-modes-telegram-channel-scope.md) — Connecting telegram with an allowlist and group boundaries.
- [Failure mode: WhatsApp channel scope](failure-modes-whatsapp-channel-scope.md) — Connecting whatsapp without exposing your personal number to strangers.
- [Failure mode: Discord channel scope](failure-modes-discord-channel-scope.md) — Connecting discord servers with per-channel rules.
- [Failure mode: Slack channel scope](failure-modes-slack-channel-scope.md) — Connecting slack workspaces with channel-level boundaries.
- [Failure mode: Signal channel scope](failure-modes-signal-channel-scope.md) — Connecting signal with registered-number discipline.
