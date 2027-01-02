# Ollama vs Granola

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2027-01-02 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Ollama

- Maker: Ollama
- Type: Local-first model runtime and assistant backend for running open models on your own machine, with CLI, local API and optional cloud models
- Reference: [Ollama reference](../../agents/ollama/README.md) (933 files, 80 skills)
- Pricing snapshot: Local use: $0 — run models on your own hardware with no subscription (official pricing page, checked 2026-12-29)
- Documented limits: Ollama is a model runtime and assistant backend, not a complete personal agent by itself: memory, channels, scheduling and task execution must come from an app or agent framework built on it
- GitHub: https://github.com/ollama/ollama — 191,998 stars and 20,030 forks, measured 2026-12-31; licence: MIT License for the Ollama software (GitHub API licence: MIT, measured 2026-12-31); each downloaded model keeps its own upstream licence

## Granola

- Maker: Granola
- Type: Bot-free AI notepad for meetings that transcribes device audio in the background, enhances your own rough notes, and lets you chat and search across meetings
- Reference: [Granola reference](../../agents/granola/README.md) (933 files, 80 skills)
- Pricing snapshot: Basic: $0/user/month — 30 days of meeting history, AI notes and chat, shared folders, templates, voice typing, Slack, MCP for personal notes from the last 30 days
- Documented limits: Consent for transcription is your responsibility and varies by jurisdiction; notify participants
- GitHub: No official public product repository found as of 2026-12-31; proprietary SaaS, no open-source licence, no star count claimed

## Cost note

Compare the dated pricing snapshots above and confirm on official pages before paying; free tiers and usage caps change quietly.

## Decide in one week

Run the same five real tasks on both, score completion and corrections, test data export/deletion, and keep the one whose documented limits fit your volume. See [use-case guides](../../guides/choose-agent/README.md).
