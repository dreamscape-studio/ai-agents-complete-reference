# Ollie vs SillyTavern

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Ollie

- Maker: Confabulation Corporation
- Type: Hosted text-message family/personal assistant — SHUT DOWN effective 2026-11-06
- Reference: [Ollie reference](../../agents/ollie/README.md) (801 files, 80 skills)
- Pricing snapshot: No current price: Ollie shut down on 2026-11-06; billing was to be cancelled with refunds for partial/unused months; (Historical) Free: $0/month, 50 messages/month plus 6/day; (Historical) Everyday: $25/month, 150 messages/month plus 10/day, one subscription per family group, top-ups $0.30/message
- Documented limits: Service is closed; it cannot be adopted as a current product; The shutdown is a continuity-risk lesson for hosted agents holding family memory
- GitHub: No official public product repository found as of 2026-12-25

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
