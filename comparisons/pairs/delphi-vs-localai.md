# Delphi vs LocalAI

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Delphi

- Maker: Delphi, founded by Dara Ladjevardian
- Type: Hosted Digital Mind: an expert digital twin and public knowledge network reached by chat and voice
- Reference: [Delphi reference](../../agents/delphi/README.md) (801 files, 80 skills)
- Pricing snapshot: Free: $0; 1M training words, network chat/voice, Discover, Insights, 40+ languages; Scaler: $5,000/year; 12M training words, 10 integrations, Pro Voice, Slack/Telegram, Actions, up to 20 product recommendations, 3 collaborators; Scaler + API: $10,000/year; 20M training words, unlimited integrations, SSO, one live API key at 500 requests/day
- Documented limits: Primarily an audience-facing representation of a person, not a general task-performing personal assistant; Own-channel deployment is expensive: the first Premium tier is $5,000/year with no monthly option
- GitHub: No official public product repository verified as of 2026-12-27; no star count claimed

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
