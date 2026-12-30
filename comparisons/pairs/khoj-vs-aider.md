# Khoj vs Aider

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Khoj

- Maker: Khoj Inc. and open-source contributors
- Type: Self-hosted open-source personal AI second brain over your documents and the web, with custom agents and scheduled automations
- Reference: [Khoj reference](../../agents/khoj/README.md) (801 files, 80 skills)
- Pricing snapshot: Self-hosted software: $0 licence fee under AGPL-3.0; You pay your own server and any cloud LLM API usage; local models can cost $0 in API fees; No hosted Khoj Cloud plan: the cloud service has shut down (checked 2026-12-26)
- Documented limits: Maintenance mode: only bug fixes and targeted high-value features; successor project is Pipali; Khoj Cloud is shut down; self-hosting means you run, secure, back up and upgrade the server
- GitHub: khoj-ai/khoj (AGPL-3.0): 38,569 stars, 2,612 forks, measured 2026-12-30 via GitHub API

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
