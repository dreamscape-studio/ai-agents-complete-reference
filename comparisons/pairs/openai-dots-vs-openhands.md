# OpenAI dots vs OpenHands

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2027-01-02 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## OpenAI dots

- Maker: OpenAI
- Type: Hosted always-on personal agent inside ChatGPT, with its own cloud computer and browser
- Reference: [OpenAI dots reference](../../agents/openai-dots/README.md) (933 files, 80 skills)
- Pricing snapshot: Dots are not sold standalone; one dot is included with ChatGPT Plus at $20/month billed monthly, 18+ in supported regions, rollout may not have reached every eligible account (checked 2026-12-29)
- Documented limits: Dots can still make mistakes; OpenAI itself says to review consequential work
- GitHub: No official public product repository found as of 2026-12-25; no star count is claimed. An unrelated third-party repository also named "dots" exists and is not OpenAI's product

## OpenHands

- Maker: All Hands AI
- Type: Open-source platform for AI coding agents: run an autonomous software-development agent in a sandboxed workspace locally, self-hosted, or in OpenHands Cloud, with your own model keys
- Reference: [OpenHands reference](../../agents/openhands/README.md) (933 files, 80 skills)
- Pricing snapshot: Open Source (Agent Canvas, self-hosted): $0 software cost under MIT — bring your own model key; model usage is billed by your provider (checked 2027-01-02)
- Documented limits: Approval caution: the agent runs code and shell commands in its sandbox — review diffs and test results before merging, and never give it production credentials
- GitHub: https://github.com/OpenHands/OpenHands — 96,844 stars and 13,068 forks measured 2026-12-21; licence: MIT (main repository and SDK; check each repository's own licence); latest release v1.60.1 (2027-01-01)

## Cost note

Compare the dated pricing snapshots above and confirm on official pages before paying; free tiers and usage caps change quietly.

## Decide in one week

Run the same five real tasks on both, score completion and corrections, test data export/deletion, and keep the one whose documented limits fit your volume. See [use-case guides](../../guides/choose-agent/README.md).
