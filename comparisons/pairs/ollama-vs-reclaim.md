# Ollama vs Reclaim

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2027-01-01 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Ollama

- Maker: Ollama
- Type: Local-first model runtime and assistant backend for running open models on your own machine, with CLI, local API and optional cloud models
- Reference: [Ollama reference](../../agents/ollama/README.md) (889 files, 80 skills)
- Pricing snapshot: Local use: $0 — run models on your own hardware with no subscription (official pricing page, checked 2026-12-29)
- Documented limits: Ollama is a model runtime and assistant backend, not a complete personal agent by itself: memory, channels, scheduling and task execution must come from an app or agent framework built on it
- GitHub: https://github.com/ollama/ollama — 191,998 stars and 20,030 forks, measured 2026-12-31; licence: MIT License for the Ollama software (GitHub API licence: MIT, measured 2026-12-31); each downloaded model keeps its own upstream licence

## Reclaim

- Maker: Dropbox (Reclaim.ai)
- Type: AI calendar and scheduling assistant layered on Google Calendar or Outlook that auto-schedules focus time, habits, tasks, buffers and smart meetings by priority
- Reference: [Reclaim reference](../../agents/reclaim/README.md) (889 files, 80 skills)
- Pricing snapshot: Lite: free forever, 1 user — 1-week scheduling range, up to 2 connected calendars, 1 Scheduling Link, 1 Habit, Google Tasks
- Documented limits: Auto-rescheduling can move flexible events unexpectedly without locking settings; review moves weekly
- GitHub: No official public product repository found as of 2026-12-31; proprietary SaaS (Dropbox), no open-source licence, no star count claimed

## Cost note

Compare the dated pricing snapshots above and confirm on official pages before paying; free tiers and usage caps change quietly.

## Decide in one week

Run the same five real tasks on both, score completion and corrections, test data export/deletion, and keep the one whose documented limits fit your volume. See [use-case guides](../../guides/choose-agent/README.md).
