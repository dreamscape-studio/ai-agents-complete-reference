# Fambot vs SillyTavern

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Fambot

- Maker: Fambot (founded by David Reich, Greg Karlin and Jason Morrow; publicly launched 2026-09-01)
- Type: Family-logistics AI assistant for parents; email/calendar reader with daily text digest. Beta product
- Reference: [Fambot reference](../../agents/fambot/README.md) (801 files, 80 skills)
- Pricing snapshot: Current: free while in beta, $0, no credit card required; Future: a free tier and a paid tier will be offered later; the free tier will remain usable; Paid price is not published; do not quote launch-comment estimates as a price
- Documented limits: Beta product launched September 2026; pricing, limits and features can change before general availability; Integration scope narrow or unclear: FAQ says Gmail/Google Calendar today, other material names more — NOT VERIFIED which is live for a new user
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
