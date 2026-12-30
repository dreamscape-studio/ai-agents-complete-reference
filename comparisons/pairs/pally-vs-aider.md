# Pally vs Aider

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Pally

- Maker: Pally Technologies, Inc.
- Type: Closed cloud assistant inside existing messaging apps; optional cloud Mac
- Reference: [Pally reference](../../agents/pally/README.md) (802 files, 81 skills)
- Pricing snapshot: Free: $0, described as almost unlimited usage; the limit refills through the week and chat continues at the limit; Cloud Mac add-on: $95/month; Pally VIP: $1,000/month or $10,000/year, invitation-only (pricing page updated 2026-10-27); current availability NOT VERIFIED
- Documented limits: Numerical usage limit is unpublished; Privacy policy states data may train/evaluate Pally models unless you opt out (Google data excluded from generalised training)
- GitHub: No official public product repository found as of 2026-12-25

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
