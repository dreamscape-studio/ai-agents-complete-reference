# rabbit OS3 vs AnythingLLM

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## rabbit OS3

- Maker: rabbit inc. (founded by Jesse Lyu)
- Type: Cloud-coordinated agentic operating system / personal agent platform across web, desktop, messaging, connected computers and optional r1 hardware
- Reference: [rabbit OS3 reference](../../agents/rabbit-os3/README.md) (801 files, 80 skills)
- Pricing snapshot: New accounts: one-time free rabbit-hosted usage plus 30 free phone minutes, no card/key required; Rabbit-hosted plans: $20/month (30 phone minutes/week), $99/month (60/week), $199/month (120/week); Weekly usage allowance refreshes Friday 12:00 UTC, no carry-over; five-hour short-term limits also apply; exact task allowance unpublished
- Documented limits: High-privilege local agent: terminal/file/app control is powerful and risky, especially in full-access modes; Hybrid cloud design: chats, memory and task content pass through rabbit/model provider even when execution is local
- GitHub: No official public product repository found as of 2026-12-25

## AnythingLLM

- Maker: Mintplex Labs
- Type: A local-first, open-source AI workspace for document chat, retrieval-augmented generation, and agents across desktop, self-hosted, and managed-cloud deployments
- Reference: [AnythingLLM reference](../../agents/anythingllm/README.md) (801 files, 80 skills)
- Pricing snapshot: Snapshot checked 2026-12-28: AnythingLLM Desktop for macOS, Windows, and Linux is free, and the MIT-licensed Docker edition is free to self-host, excluding infrastructure and any external model costs; AnythingLLM Cloud Basic is listed at $50 per month for a private hosted instance with a custom subdomain; users bring their own LLM API key; AnythingLLM Cloud Pro is listed at $99 per month with priority resources and a 72-hour support SLA; model-provider charges remain separate
- Documented limits: Hosted Cloud has no built-in LLM and requires a connected local runtime or a cloud-provider API key; Hosted Cloud does not support custom coded agents or MCP servers, according to the official limitations page
- GitHub: Mintplex-Labs/anything-llm measured on 2026-12-30: 69,788 stars, 7,970 forks, MIT License

## Cost note

Compare the dated pricing snapshots above and confirm on official pages before paying; free tiers and usage caps change quietly.

## Decide in one week

Run the same five real tasks on both, score completion and corrections, test data export/deletion, and keep the one whose documented limits fit your volume. See [use-case guides](../../guides/choose-agent/README.md).
