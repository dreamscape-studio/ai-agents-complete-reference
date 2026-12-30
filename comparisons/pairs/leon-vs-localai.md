# Leon vs LocalAI

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Leon

- Maker: Louis Grenard (@grenlouis), started 2017, first open-source release 2019
- Type: Open-source, self-hosted personal AI assistant with its own agent loop (MIT)
- Reference: [Leon reference](../../agents/leon/README.md) (801 files, 80 skills)
- Pricing snapshot: Leon software: $0, open source under MIT; Hosted Leon subscription: none verified; NOT VERIFIED as a current commercial offering; Owner costs: optional remote-model API fees, electricity/hosting and hardware
- Documented limits: Leon Desktop 2.0 is explicitly pre-alpha; interfaces and behaviour may change; New 2.0 documentation is still being written; older guides mostly describe the previous version
- GitHub: Official repository leon-ai/leon: 17,803 stars, 1,510 forks, measured 2026-12-30 via GitHub API

## LocalAI

- Maker: LocalAI community (mudler)
- Type: Self-hosted open-source AI engine and personal/team assistant with saved agents, chats, files and multimodal models on your own hardware behind OpenAI/Anthropic-compatible APIs
- Reference: [LocalAI reference](../../agents/localai/README.md) (801 files, 80 skills)
- Pricing snapshot: Software: $0 — free and open source under MIT; no paid or hosted plan found on the official site or repository (checked 2026-12-30; hosted pricing NOT VERIFIED); Running costs: your hardware, electricity and model downloads; GPU optional; Model costs: none for local weights, but each model's licence governs commercial use
- Documented limits: More an engine and platform than a turnkey consumer assistant: setup and model choice are on you; Model licences vary and some bar commercial use; the MIT code licence does not cover weights
- GitHub: https://github.com/mudler/LocalAI — 51,232 stars and 4,764 forks, measured 2026-12-30; licence: MIT for the LocalAI code, model weights and backends under their own licences

## Cost note

Compare the dated pricing snapshots above and confirm on official pages before paying; free tiers and usage caps change quietly.

## Decide in one week

Run the same five real tasks on both, score completion and corrections, test data export/deletion, and keep the one whose documented limits fit your volume. See [use-case guides](../../guides/choose-agent/README.md).
