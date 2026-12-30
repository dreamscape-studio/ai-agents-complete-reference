# Folk vs Jan

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Folk

- Maker: Nozomio Labs; legal name Nozomio, Inc. in privacy policy and terms
- Type: Hosted messaging-native personal agent with characters, memory, skills, and a private cloud computer / sandbox per account (some accounts, per privacy policy)
- Reference: [Folk reference](../../agents/folk/README.md) (801 files, 80 skills)
- Pricing snapshot: Free: no card, subscription, or trial required to chat with characters, create characters, or play stories; daily usage limits apply and may differ by region (checked 2026-12-29); folk+ optional add-on (extras such as more call time, no ads): $7.99/week or $14.99/month in the US per the official FAQ; purchase screen shows local price and renewal terms; Accounts without a paid plan may see labelled sponsored cards; subscriptions started before folk became free continue until cancelled
- Documented limits: Character/chat-first surface: task execution depth beyond chat is NOT VERIFIED; Daily usage limits apply and may differ by region
- GitHub: NOT VERIFIED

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
