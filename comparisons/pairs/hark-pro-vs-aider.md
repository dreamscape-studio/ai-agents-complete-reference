# Hark Pro vs Aider

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Hark Pro

- Maker: Hark (legal name reported as Hark Labs, Inc. — NOT VERIFIED from official pages checked)
- Type: Closed cloud personal-agent app with a cloud computer-use agent (Handoff)
- Reference: [Hark Pro reference](../../agents/hark-pro/README.md) (801 files, 80 skills)
- Pricing snapshot: Hark Pro: $0/month, all features, unpublished usage cap; Hark Pro2: $20/month for 2x usage; Hark Pro3: $100/month for 10x usage
- Documented limits: Usage limits are described only as multiples, not concrete quotas; Work happens in Hark's cloud, not solely on your device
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
