# Khoj vs Ollama

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Khoj

- Maker: Khoj Inc. and open-source contributors
- Type: Self-hosted open-source personal AI second brain over your documents and the web, with custom agents and scheduled automations
- Reference: [Khoj reference](../../agents/khoj/README.md) (801 files, 80 skills)
- Pricing snapshot: Self-hosted software: $0 licence fee under AGPL-3.0; You pay your own server and any cloud LLM API usage; local models can cost $0 in API fees; No hosted Khoj Cloud plan: the cloud service has shut down (checked 2026-12-26)
- Documented limits: Maintenance mode: only bug fixes and targeted high-value features; successor project is Pipali; Khoj Cloud is shut down; self-hosting means you run, secure, back up and upgrade the server
- GitHub: khoj-ai/khoj (AGPL-3.0): 38,569 stars, 2,612 forks, measured 2026-12-30 via GitHub API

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
