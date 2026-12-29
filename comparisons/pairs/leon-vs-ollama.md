# Leon vs Ollama

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-29 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Leon

- Maker: Louis Grenard (@grenlouis), started 2017, first open-source release 2019
- Type: Open-source, self-hosted personal AI assistant with its own agent loop (MIT)
- Reference: [Leon reference](../../agents/leon/README.md) (757 files, 80 skills)
- Pricing snapshot: Leon software: $0, open source under MIT
- Documented limits: Leon Desktop 2.0 is explicitly pre-alpha; interfaces and behaviour may change
- GitHub: Official repository leon-ai/leon: 17,803 stars, 1,508 forks, measured 2026-12-29 via GitHub API

## Ollama

- Maker: Ollama
- Type: Local-first model runtime and assistant backend for running open models on your own machine, with CLI, local API and optional cloud models
- Reference: [Ollama reference](../../agents/ollama/README.md) (757 files, 80 skills)
- Pricing snapshot: Local use: $0 — run models on your own hardware with no subscription (official pricing page, checked 2026-12-29)
- Documented limits: Ollama is a model runtime and assistant backend, not a complete personal agent by itself: memory, channels, scheduling and task execution must come from an app or agent framework built on it
- GitHub: https://github.com/ollama/ollama — 191,772 stars and 19,974 forks, measured 2026-12-29; licence: MIT License for the Ollama software (GitHub API licence: MIT, measured 2026-12-29); each downloaded model keeps its own upstream licence

## Cost note

Compare the dated pricing snapshots above and confirm on official pages before paying; free tiers and usage caps change quietly.

## Decide in one week

Run the same five real tasks on both, score completion and corrections, test data export/deletion, and keep the one whose documented limits fit your volume. See [use-case guides](../../guides/choose-agent/README.md).
