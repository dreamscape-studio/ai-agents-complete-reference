# szn vs AnythingLLM

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## szn

- Maker: Nomadic Futures, Inc. (associated with Nikhil Gupta, formerly of Apple Siri / Apple Intelligence); pronounced 'season'
- Type: Hosted messaging-first personal assistant/agent, early preview / invitation-gated in sources checked
- Reference: [szn reference](../../agents/szn/README.md) (801 files, 80 skills)
- Pricing snapshot: Unpublished / NOT VERIFIED; Secondary sources reported free during early preview in Sep-Nov 2026; another audit found invitation gating and no readable price; Terms reportedly allow recurring paid plans billed in advance, but no paid price was found
- Documented limits: Platform risk: iMessage has no public agent API and Apple has restricted third-party iMessage services before; connection method is not publicly documented; Invitation/access-code gating; unclear country eligibility, usage caps and spending/approval rules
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
