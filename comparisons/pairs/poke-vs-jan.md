# Poke vs Jan

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-31 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Poke

- Maker: The Interaction Company of California Inc.; acquired by Cognition in July 2026 per Cognition/press reporting
- Type: Hosted messaging-native personal assistant; no separate app required for the core experience
- Reference: [Poke reference](../../agents/poke/README.md) (845 files, 80 skills)
- Pricing snapshot: Free: $0/month, no credit card; connect apps/email/calendar; small usage allowance, then a lighter mode until refill
- Documented limits: Free/Pro allowances are not published as exact numeric quotas; after the allowance Poke continues in a lighter/slower mode
- GitHub: No official public product repository found as of 2026-12-25

## Jan

- Maker: Menlo Research
- Type: Open-source local-first desktop AI assistant and model runner (Apache-2.0)
- Reference: [Jan reference](../../agents/jan/README.md) (845 files, 80 skills)
- Pricing snapshot: Jan desktop app: $0, open source; no paid desktop tier verified
- Documented limits: Local quality and speed are bounded by RAM, GPU, storage and quantisation; README guidance: 8GB RAM for 3B models, 16GB for 7B, 32GB for 13B on macOS
- GitHub: Official repository janhq/jan: 46,975 stars, 3,404 forks, measured 2026-12-31 via GitHub API

## Cost note

Compare the dated pricing snapshots above and confirm on official pages before paying; free tiers and usage caps change quietly.

## Decide in one week

Run the same five real tasks on both, score completion and corrections, test data export/deletion, and keep the one whose documented limits fit your volume. See [use-case guides](../../guides/choose-agent/README.md).
