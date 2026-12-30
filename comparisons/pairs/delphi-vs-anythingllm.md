# Delphi vs AnythingLLM

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Delphi

- Maker: Delphi, founded by Dara Ladjevardian
- Type: Hosted Digital Mind: an expert digital twin and public knowledge network reached by chat and voice
- Reference: [Delphi reference](../../agents/delphi/README.md) (801 files, 80 skills)
- Pricing snapshot: Free: $0; 1M training words, network chat/voice, Discover, Insights, 40+ languages; Scaler: $5,000/year; 12M training words, 10 integrations, Pro Voice, Slack/Telegram, Actions, up to 20 product recommendations, 3 collaborators; Scaler + API: $10,000/year; 20M training words, unlimited integrations, SSO, one live API key at 500 requests/day
- Documented limits: Primarily an audience-facing representation of a person, not a general task-performing personal assistant; Own-channel deployment is expensive: the first Premium tier is $5,000/year with no monthly option
- GitHub: No official public product repository verified as of 2026-12-27; no star count claimed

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
