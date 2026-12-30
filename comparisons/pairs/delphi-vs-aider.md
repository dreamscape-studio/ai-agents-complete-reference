# Delphi vs Aider

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Delphi

- Maker: Delphi, founded by Dara Ladjevardian
- Type: Hosted Digital Mind: an expert digital twin and public knowledge network reached by chat and voice
- Reference: [Delphi reference](../../agents/delphi/README.md) (801 files, 80 skills)
- Pricing snapshot: Free: $0; 1M training words, network chat/voice, Discover, Insights, 40+ languages; Scaler: $5,000/year; 12M training words, 10 integrations, Pro Voice, Slack/Telegram, Actions, up to 20 product recommendations, 3 collaborators; Scaler + API: $10,000/year; 20M training words, unlimited integrations, SSO, one live API key at 500 requests/day
- Documented limits: Primarily an audience-facing representation of a person, not a general task-performing personal assistant; Own-channel deployment is expensive: the first Premium tier is $5,000/year with no monthly option
- GitHub: No official public product repository verified as of 2026-12-27; no star count claimed

## Aider

- Maker: Aider-AI (created by Paul Gauthier)
- Type: Open-source terminal AI pair-programming tool that edits code in a local Git repository using a chosen LLM
- Reference: [Aider reference](../../agents/aider/README.md) (801 files, 80 skills)
- Pricing snapshot: Snapshot checked 2026-12-28: Aider itself is free open-source software under Apache-2.0, with no Aider subscription or seat price found on its official site; Lowest self-serve monthly Aider price: $0 USD; Hosted LLM use is paid separately to the chosen provider, normally by token usage on the user's own API key
- Documented limits: A capable model is still required: hosted APIs need an account and key, while local models need suitable hardware and context settings; Hosted-model token costs vary with repository context, added files, chat history, and model choice, so monthly spend is not fixed
- GitHub: Aider-AI/aider on GitHub: 50,651 stars and 5,227 forks, Apache License 2.0, measured 2026-12-30

## Cost note

Compare the dated pricing snapshots above and confirm on official pages before paying; free tiers and usage caps change quietly.

## Decide in one week

Run the same five real tasks on both, score completion and corrections, test data export/deletion, and keep the one whose documented limits fit your volume. See [use-case guides](../../guides/choose-agent/README.md).
