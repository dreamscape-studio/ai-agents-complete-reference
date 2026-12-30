# Folk vs AnythingLLM

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Folk

- Maker: Nozomio Labs; legal name Nozomio, Inc. in privacy policy and terms
- Type: Hosted messaging-native personal agent with characters, memory, skills, and a private cloud computer / sandbox per account (some accounts, per privacy policy)
- Reference: [Folk reference](../../agents/folk/README.md) (801 files, 80 skills)
- Pricing snapshot: Free: no card, subscription, or trial required to chat with characters, create characters, or play stories; daily usage limits apply and may differ by region (checked 2026-12-29); folk+ optional add-on (extras such as more call time, no ads): $7.99/week or $14.99/month in the US per the official FAQ; purchase screen shows local price and renewal terms; Accounts without a paid plan may see labelled sponsored cards; subscriptions started before folk became free continue until cancelled
- Documented limits: Character/chat-first surface: task execution depth beyond chat is NOT VERIFIED; Daily usage limits apply and may differ by region
- GitHub: NOT VERIFIED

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
