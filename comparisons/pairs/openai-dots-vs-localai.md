# OpenAI dots vs LocalAI

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## OpenAI dots

- Maker: OpenAI
- Type: Hosted always-on personal agent inside ChatGPT, with its own cloud computer and browser
- Reference: [OpenAI dots reference](../../agents/openai-dots/README.md) (801 files, 80 skills)
- Pricing snapshot: Dots are not sold standalone; one dot is included with ChatGPT Plus at $20/month billed monthly, 18+ in supported regions, rollout may not have reached every eligible account (checked 2026-12-29); Included with ChatGPT Pro: $100/month (Pro 100), $200/month (Pro 200), $500/month (Pro 500), billed monthly; ChatGPT Business Standard: $20/seat/month billed annually or $25/seat/month monthly; Business Premium: $100/seat/month billed annually or $125/seat/month monthly
- Documented limits: NOT VERIFIED
- GitHub: No official public product repository found as of 2026-12-25; no star count is claimed. An unrelated third-party repository also named "dots" exists and is not OpenAI's product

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
