# goose vs LM Studio

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-29 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## goose

- Maker: Agentic AI Foundation (Linux Foundation); originally created by Block
- Type: Open-source local general-purpose AI agent with desktop app, CLI and API, MCP-native and model-agnostic
- Reference: [goose reference](../../agents/goose/README.md) (757 files, 80 skills)
- Pricing snapshot: goose software: $0 under Apache-2.0
- Documented limits: It can run real shell commands: wrong approvals can damage files or leak data; review before allowing
- GitHub: aaif-goose/goose (Apache-2.0): 58,336 stars, 6,857 forks, measured 2026-12-29 via GitHub API

## LM Studio

- Maker: Element Labs, Inc. (founded by Yagil Burowski)
- Type: Free proprietary desktop app for macOS, Windows and Linux to download, chat with and serve open-weight LLMs locally, plus headless daemon, CLI and SDKs
- Reference: [LM Studio reference](../../agents/lm-studio/README.md) (757 files, 80 skills)
- Pricing snapshot: LM Studio app + llmster (local): $0, free for personal and work use since 2025-07-08; you supply the hardware
- Documented limits: Proprietary app: GUI and llmster runtime are closed-source; only CLI, SDKs and MLX engine are MIT
- GitHub: Desktop app is proprietary; official org lmstudio-ai open-source components measured 2026-12-29: lms CLI 5,530 stars, lmstudio-js 1,832, mlx-engine 1,218, lmstudio-python 899, all MIT

## Cost note

Compare the dated pricing snapshots above and confirm on official pages before paying; free tiers and usage caps change quietly.

## Decide in one week

Run the same five real tasks on both, score completion and corrections, test data export/deletion, and keep the one whose documented limits fit your volume. See [use-case guides](../../guides/choose-agent/README.md).
