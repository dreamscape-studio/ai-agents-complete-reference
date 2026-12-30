# rabbit OS3 vs Leon

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## rabbit OS3

- Maker: rabbit inc. (founded by Jesse Lyu)
- Type: Cloud-coordinated agentic operating system / personal agent platform across web, desktop, messaging, connected computers and optional r1 hardware
- Reference: [rabbit OS3 reference](../../agents/rabbit-os3/README.md) (801 files, 80 skills)
- Pricing snapshot: New accounts: one-time free rabbit-hosted usage plus 30 free phone minutes, no card/key required; Rabbit-hosted plans: $20/month (30 phone minutes/week), $99/month (60/week), $199/month (120/week); Weekly usage allowance refreshes Friday 12:00 UTC, no carry-over; five-hour short-term limits also apply; exact task allowance unpublished
- Documented limits: High-privilege local agent: terminal/file/app control is powerful and risky, especially in full-access modes; Hybrid cloud design: chats, memory and task content pass through rabbit/model provider even when execution is local
- GitHub: No official public product repository found as of 2026-12-25

## Leon

- Maker: Louis Grenard (@grenlouis), started 2017, first open-source release 2019
- Type: Open-source, self-hosted personal AI assistant with its own agent loop (MIT)
- Reference: [Leon reference](../../agents/leon/README.md) (801 files, 80 skills)
- Pricing snapshot: Leon software: $0, open source under MIT; Hosted Leon subscription: none verified; NOT VERIFIED as a current commercial offering; Owner costs: optional remote-model API fees, electricity/hosting and hardware
- Documented limits: Leon Desktop 2.0 is explicitly pre-alpha; interfaces and behaviour may change; New 2.0 documentation is still being written; older guides mostly describe the previous version
- GitHub: Official repository leon-ai/leon: 17,803 stars, 1,510 forks, measured 2026-12-30 via GitHub API

## Cost note

Compare the dated pricing snapshots above and confirm on official pages before paying; free tiers and usage caps change quietly.

## Decide in one week

Run the same five real tasks on both, score completion and corrections, test data export/deletion, and keep the one whose documented limits fit your volume. See [use-case guides](../../guides/choose-agent/README.md).
