# Pi vs Jan

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Pi

- Maker: Inflection AI
- Type: Hosted conversational personal AI companion for web, iPhone and Android, centred on voice conversation, memory and everyday talk
- Reference: [Pi reference](../../agents/pi/README.md) (801 files, 80 skills)
- Pricing snapshot: Free: $0 on web, iPhone and Android; no paid consumer tier and no in-app purchases found 2026-12-26; Usage caps/cooldowns ration heavy free use; numeric cap NOT VERIFIED; Inflection for Enterprise is a separate custom-quoted product, not a Pi upgrade
- Documented limits: No documented connectors to email, calendar, files or office apps; it talks, it does not execute delegated work; No image generation, upload or editing documented in sources checked
- GitHub: No official public product repository found as of 2026-12-26; no star count claimed

## Jan

- Maker: Menlo Research
- Type: Open-source local-first desktop AI assistant and model runner (Apache-2.0)
- Reference: [Jan reference](../../agents/jan/README.md) (801 files, 80 skills)
- Pricing snapshot: Jan desktop app: $0, open source; no paid desktop tier verified; Local models: no Jan subscription fee; owner pays for hardware, storage and electricity; Cloud models, search and MCP services: paid by the user to the chosen provider; exact prices NOT VERIFIED here
- Documented limits: Local quality and speed are bounded by RAM, GPU, storage and quantisation; README guidance: 8GB RAM for 3B models, 16GB for 7B, 32GB for 13B on macOS; Offline applies to local-model use; cloud providers, web search/fetch, downloads and external MCP services send data outside the machine
- GitHub: Official repository janhq/jan: 46,953 stars, 3,397 forks, measured 2026-12-30 via GitHub API

## Cost note

Compare the dated pricing snapshots above and confirm on official pages before paying; free tiers and usage caps change quietly.

## Decide in one week

Run the same five real tasks on both, score completion and corrections, test data export/deletion, and keep the one whose documented limits fit your volume. See [use-case guides](../../guides/choose-agent/README.md).
