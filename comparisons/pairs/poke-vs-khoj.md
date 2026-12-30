# Poke vs Khoj

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Poke

- Maker: The Interaction Company of California Inc.; acquired by Cognition in July 2026 per Cognition/press reporting
- Type: Hosted messaging-native personal assistant; no separate app required for the core experience
- Reference: [Poke reference](../../agents/poke/README.md) (801 files, 80 skills)
- Pricing snapshot: Free: $0/month, no credit card; connect apps/email/calendar; small usage allowance, then a lighter mode until refill; Pro: $19/month billed monthly; stronger models, real-time background automations, higher limits, priority support; Ultra: $199/month billed monthly; strongest models, highest automation limits, pay-as-you-go beyond included credits
- Documented limits: Free/Pro allowances are not published as exact numeric quotas; after the allowance Poke continues in a lighter/slower mode; Proactive/background automation value is mainly on paid plans
- GitHub: No official public product repository found as of 2026-12-25

## Khoj

- Maker: Khoj Inc. and open-source contributors
- Type: Self-hosted open-source personal AI second brain over your documents and the web, with custom agents and scheduled automations
- Reference: [Khoj reference](../../agents/khoj/README.md) (801 files, 80 skills)
- Pricing snapshot: Self-hosted software: $0 licence fee under AGPL-3.0; You pay your own server and any cloud LLM API usage; local models can cost $0 in API fees; No hosted Khoj Cloud plan: the cloud service has shut down (checked 2026-12-26)
- Documented limits: Maintenance mode: only bug fixes and targeted high-value features; successor project is Pipali; Khoj Cloud is shut down; self-hosting means you run, secure, back up and upgrade the server
- GitHub: khoj-ai/khoj (AGPL-3.0): 38,569 stars, 2,612 forks, measured 2026-12-30 via GitHub API

## Cost note

Compare the dated pricing snapshots above and confirm on official pages before paying; free tiers and usage caps change quietly.

## Decide in one week

Run the same five real tasks on both, score completion and corrections, test data export/deletion, and keep the one whose documented limits fit your volume. See [use-case guides](../../guides/choose-agent/README.md).
