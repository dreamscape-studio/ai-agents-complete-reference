# Delphi vs SillyTavern

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Delphi

- Maker: Delphi, founded by Dara Ladjevardian
- Type: Hosted Digital Mind: an expert digital twin and public knowledge network reached by chat and voice
- Reference: [Delphi reference](../../agents/delphi/README.md) (801 files, 80 skills)
- Pricing snapshot: Free: $0; 1M training words, network chat/voice, Discover, Insights, 40+ languages; Scaler: $5,000/year; 12M training words, 10 integrations, Pro Voice, Slack/Telegram, Actions, up to 20 product recommendations, 3 collaborators; Scaler + API: $10,000/year; 20M training words, unlimited integrations, SSO, one live API key at 500 requests/day
- Documented limits: Primarily an audience-facing representation of a person, not a general task-performing personal assistant; Own-channel deployment is expensive: the first Premium tier is $5,000/year with no monthly option
- GitHub: No official public product repository verified as of 2026-12-27; no star count claimed

## SillyTavern

- Maker: SillyTavern community
- Type: Locally installed LLM frontend for power users: character and persona chat, lorebooks, group chats and deep prompt control over any local or cloud model
- Reference: [SillyTavern reference](../../agents/sillytavern/README.md) (801 files, 80 skills)
- Pricing snapshot: Software: $0 — always free and open source under AGPL-3.0; no hosted service and no paid tier (checked 2026-12-30); Local backend: $0 per token on your own hardware; Cloud backend: whatever your API provider charges; SillyTavern adds no markup
- Documented limits: Frontend only: it ships no model, so you must connect a backend or API key before anything answers; Steep learning curve by design; not a ready-to-chat general assistant
- GitHub: https://github.com/SillyTavern/SillyTavern — 37,242 stars and 6,949 forks, measured 2026-12-30; licence: AGPL-3.0 (TavernAI 1.2.8 portions MIT; bundled fonts, icons and libraries under their own licences)

## Cost note

Compare the dated pricing snapshots above and confirm on official pages before paying; free tiers and usage caps change quietly.

## Decide in one week

Run the same five real tasks on both, score completion and corrections, test data export/deletion, and keep the one whose documented limits fit your volume. See [use-case guides](../../guides/choose-agent/README.md).
