# OpenClaw vs rabbit OS3

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## OpenClaw

- Maker: OpenClaw project / OpenClaw Foundation (originally created by Peter Steinberger per secondary sources)
- Type: Open-source, self-hosted personal-agent platform (MIT)
- Reference: [OpenClaw reference](../../agents/openclaw/README.md) (801 files, 80 skills)
- Pricing snapshot: OpenClaw software: $0 under the MIT licence; No official paid tier or hosted-service price identified; You may separately pay for model APIs/subscriptions, hosting/VPS, hardware, electricity and third-party services
- Documented limits: You own installation, updates, configuration, backups and security hardening; Broad host/account access means mistakes or compromise can affect files, credentials, messages and connected services
- GitHub: [openclaw/openclaw](https://github.com/openclaw/openclaw) — 397,066 stars, 83,308 forks, MIT, measured 2026-12-30 via GitHub API

## rabbit OS3

- Maker: rabbit inc. (founded by Jesse Lyu)
- Type: Cloud-coordinated agentic operating system / personal agent platform across web, desktop, messaging, connected computers and optional r1 hardware
- Reference: [rabbit OS3 reference](../../agents/rabbit-os3/README.md) (801 files, 80 skills)
- Pricing snapshot: New accounts: one-time free rabbit-hosted usage plus 30 free phone minutes, no card/key required; Rabbit-hosted plans: $20/month (30 phone minutes/week), $99/month (60/week), $199/month (120/week); Weekly usage allowance refreshes Friday 12:00 UTC, no carry-over; five-hour short-term limits also apply; exact task allowance unpublished
- Documented limits: High-privilege local agent: terminal/file/app control is powerful and risky, especially in full-access modes; Hybrid cloud design: chats, memory and task content pass through rabbit/model provider even when execution is local
- GitHub: No official public product repository found as of 2026-12-25

## Cost note

Compare the dated pricing snapshots above and confirm on official pages before paying; free tiers and usage caps change quietly.

## Decide in one week

Run the same five real tasks on both, score completion and corrections, test data export/deletion, and keep the one whose documented limits fit your volume. See [use-case guides](../../guides/choose-agent/README.md).
