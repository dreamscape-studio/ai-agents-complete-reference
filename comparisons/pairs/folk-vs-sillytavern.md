# Folk vs SillyTavern

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-31 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Folk

- Maker: Nozomio Labs; legal name Nozomio, Inc. in privacy policy and terms
- Type: Hosted messaging-native personal agent with characters, memory, skills, and a private cloud computer / sandbox per account (some accounts, per privacy policy)
- Reference: [Folk reference](../../agents/folk/README.md) (845 files, 80 skills)
- Pricing snapshot: Free: no card, subscription, or trial required to chat with characters, create characters, or play stories; daily usage limits apply and may differ by region (checked 2026-12-29)
- Documented limits: Character/chat-first surface: task execution depth beyond chat is NOT VERIFIED
- GitHub: NOT VERIFIED

## SillyTavern

- Maker: SillyTavern community
- Type: Locally installed LLM frontend for power users: character and persona chat, lorebooks, group chats and deep prompt control over any local or cloud model
- Reference: [SillyTavern reference](../../agents/sillytavern/README.md) (845 files, 80 skills)
- Pricing snapshot: Software: $0 — always free and open source under AGPL-3.0; no hosted service and no paid tier (checked 2026-12-30)
- Documented limits: Frontend only: it ships no model, so you must connect a backend or API key before anything answers
- GitHub: https://github.com/SillyTavern/SillyTavern — 37,277 stars and 6,957 forks, measured 2026-12-31; licence: AGPL-3.0 (TavernAI 1.2.8 portions MIT; bundled fonts, icons and libraries under their own licences)

## Cost note

Compare the dated pricing snapshots above and confirm on official pages before paying; free tiers and usage caps change quietly.

## Decide in one week

Run the same five real tasks on both, score completion and corrections, test data export/deletion, and keep the one whose documented limits fit your volume. See [use-case guides](../../guides/choose-agent/README.md).
