# Leon vs SillyTavern

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Leon

- Maker: Louis Grenard (@grenlouis), started 2017, first open-source release 2019
- Type: Open-source, self-hosted personal AI assistant with its own agent loop (MIT)
- Reference: [Leon reference](../../agents/leon/README.md) (801 files, 80 skills)
- Pricing snapshot: Leon software: $0, open source under MIT; Hosted Leon subscription: none verified; NOT VERIFIED as a current commercial offering; Owner costs: optional remote-model API fees, electricity/hosting and hardware
- Documented limits: Leon Desktop 2.0 is explicitly pre-alpha; interfaces and behaviour may change; New 2.0 documentation is still being written; older guides mostly describe the previous version
- GitHub: Official repository leon-ai/leon: 17,803 stars, 1,510 forks, measured 2026-12-30 via GitHub API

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
