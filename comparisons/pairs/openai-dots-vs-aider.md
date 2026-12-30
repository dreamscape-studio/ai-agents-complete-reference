# OpenAI dots vs Aider

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## OpenAI dots

- Maker: OpenAI
- Type: Hosted always-on personal agent inside ChatGPT, with its own cloud computer and browser
- Reference: [OpenAI dots reference](../../agents/openai-dots/README.md) (801 files, 80 skills)
- Pricing snapshot: Dots are not sold standalone; one dot is included with ChatGPT Plus at $20/month billed monthly, 18+ in supported regions, rollout may not have reached every eligible account (checked 2026-12-29); Included with ChatGPT Pro: $100/month (Pro 100), $200/month (Pro 200), $500/month (Pro 500), billed monthly; ChatGPT Business Standard: $20/seat/month billed annually or $25/seat/month monthly; Business Premium: $100/seat/month billed annually or $125/seat/month monthly
- Documented limits: NOT VERIFIED
- GitHub: No official public product repository found as of 2026-12-25; no star count is claimed. An unrelated third-party repository also named "dots" exists and is not OpenAI's product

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
