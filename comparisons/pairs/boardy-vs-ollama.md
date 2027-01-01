# Boardy vs Ollama

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2027-01-01 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Boardy

- Maker: NOT VERIFIED
- Type: Closed AI introduction service reached by message, email, and optional call; no public product API found (NOT VERIFIED as a formal statement — no official API/SDK page was found on 2026-12-25)
- Reference: [Boardy reference](../../agents/boardy/README.md) (889 files, 80 skills)
- Pricing snapshot: Free: talking to Boardy and receiving introductions cost nothing (checked 2026-12-29)
- Documented limits: You do not browse profiles or pick matches; Boardy decides fit, and the right person may not be in its network yet
- GitHub: No official public product repository found as of 2026-12-25; no star count is claimed

## Ollama

- Maker: Ollama
- Type: Local-first model runtime and assistant backend for running open models on your own machine, with CLI, local API and optional cloud models
- Reference: [Ollama reference](../../agents/ollama/README.md) (889 files, 80 skills)
- Pricing snapshot: Local use: $0 — run models on your own hardware with no subscription (official pricing page, checked 2026-12-29)
- Documented limits: Ollama is a model runtime and assistant backend, not a complete personal agent by itself: memory, channels, scheduling and task execution must come from an app or agent framework built on it
- GitHub: https://github.com/ollama/ollama — 191,998 stars and 20,030 forks, measured 2026-12-31; licence: MIT License for the Ollama software (GitHub API licence: MIT, measured 2026-12-31); each downloaded model keeps its own upstream licence

## Cost note

Compare the dated pricing snapshots above and confirm on official pages before paying; free tiers and usage caps change quietly.

## Decide in one week

Run the same five real tasks on both, score completion and corrections, test data export/deletion, and keep the one whose documented limits fit your volume. See [use-case guides](../../guides/choose-agent/README.md).
