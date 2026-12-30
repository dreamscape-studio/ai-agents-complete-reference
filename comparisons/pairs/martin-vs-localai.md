# Martin vs LocalAI

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Martin

- Maker: DCWU, Inc. (App Store provider; developer name Martin AI). Founded 2023, Y Combinator Summer 2023
- Type: Personal AI assistant / executive-assistant style agent for one individual, reachable across communication channels
- Reference: [Martin reference](../../agents/martin/README.md) (801 files, 80 skills)
- Pricing snapshot: Basic: $21/month billed yearly or $35/month billed monthly — basic models, limited proactive actions, 2 tasks at a time; Pro: $30/month billed yearly or $49/month billed monthly — most advanced models, unlimited proactive actions and custom tasks; 7-day free trial, cancel anytime; no permanent free plan listed
- Documented limits: No free plan; Basic limited to 2 tasks at a time, limited proactive actions, basic models; Key background features are Pro-only
- GitHub: No official public product repository found as of 2026-12-25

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
