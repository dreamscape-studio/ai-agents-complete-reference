# Lindy vs Ollama

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Lindy

- Maker: Crivello Corp, doing business as Lindy (founder/CEO Flo Crivello per Lindy material)
- Type: Hosted AI teammate / AI employee for individuals and teams, centred on Slack and connected work tools
- Reference: [Lindy reference](../../agents/lindy/README.md) (801 files, 80 skills)
- Pricing snapshot: Official pages conflicted on 2026-12-25 — verify in workspace Billing before purchase; Homepage version: free to start with $50 credits for 7 days; Team from $49.99/month per active user, 5,000 credits each pooled; top-ups $10 per 1,000 credits; Enterprise custom; Pricing-page version: Plus $29.99/month per user (3,000 credits), Pro $99.99 (15,000), Max $199.99 (35,000), Enterprise custom
- Documented limits: Per-active-user billing grows quickly because anyone using Lindy in Slack takes a seat; No permanent free plan; free credits/trial last 7 days
- GitHub: No official public product repository found as of 2026-12-25

## Ollama

- Maker: Ollama
- Type: Local-first model runtime and assistant backend for running open models on your own machine, with CLI, local API and optional cloud models
- Reference: [Ollama reference](../../agents/ollama/README.md) (801 files, 80 skills)
- Pricing snapshot: Local use: $0 — run models on your own hardware with no subscription (official pricing page, checked 2026-12-29); Pay as you go (cloud): $0 base, pay per token for cloud models, 3 concurrent requests, no service fees (official pricing page, checked 2026-12-29); Pro (cloud): $16.67/month billed annually ($200/year) with $60 of usage credits per month and access to larger pro models; $20/month monthly billing reported on the official pricing page in December 2026 checks
- Documented limits: Ollama is a model runtime and assistant backend, not a complete personal agent by itself: memory, channels, scheduling and task execution must come from an app or agent framework built on it; Local quality and speed are bounded by the user's RAM, VRAM and CPU/GPU; large models may not fit or may run slowly on consumer hardware
- GitHub: https://github.com/ollama/ollama — 191,890 stars and 20,011 forks, measured 2026-12-30; licence: MIT License for the Ollama software (GitHub API licence: MIT, measured 2026-12-30); each downloaded model keeps its own upstream licence

## Cost note

Compare the dated pricing snapshots above and confirm on official pages before paying; free tiers and usage caps change quietly.

## Decide in one week

Run the same five real tasks on both, score completion and corrections, test data export/deletion, and keep the one whose documented limits fit your volume. See [use-case guides](../../guides/choose-agent/README.md).
