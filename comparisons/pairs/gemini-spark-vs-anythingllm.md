# Gemini Spark vs AnythingLLM

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Gemini Spark

- Maker: Google
- Type: Managed cloud personal agent inside the Gemini app (mobile, Mac, web)
- Reference: [Gemini Spark reference](../../agents/gemini-spark/README.md) (801 files, 80 skills)
- Pricing snapshot: Tasks in Gemini (successor to Gemini Spark) is free of charge; Google stated on 2026-12-14 that everyday tasks were already free in 190+ countries (checked 2026-12-29); Available everywhere Gemini Apps are supported except the EEA, Nigeria, Switzerland, and the UK; 18+, personal Google Account, History on; work/school accounts not supported; Optional US Google AI subscriptions raise Tasks access: AI Plus $4.99/month, AI Pro $19.99/month, AI Ultra 5x $99.99/month, AI Ultra 20x $199.99/month
- Documented limits: Up to 15 tasks running at a given time; a schedule will not run while 15 are already running.; Compute-based usage limits factor in prompt complexity, features used, and chat length; limits refresh every five hours until a weekly cap (May 2026 subscription post) and increase with higher subscriptions.
- GitHub: No official public product repository found as of 2026-12-25; no star count claimed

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
