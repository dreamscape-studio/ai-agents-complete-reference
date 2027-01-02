# OpenHands vs AutoGPT

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2027-01-02 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## OpenHands

- Maker: All Hands AI
- Type: Open-source platform for AI coding agents: run an autonomous software-development agent in a sandboxed workspace locally, self-hosted, or in OpenHands Cloud, with your own model keys
- Reference: [OpenHands reference](../../agents/openhands/README.md) (933 files, 80 skills)
- Pricing snapshot: Open Source (Agent Canvas, self-hosted): $0 software cost under MIT — bring your own model key; model usage is billed by your provider (checked 2027-01-02)
- Documented limits: Approval caution: the agent runs code and shell commands in its sandbox — review diffs and test results before merging, and never give it production credentials
- GitHub: https://github.com/OpenHands/OpenHands — 96,844 stars and 13,068 forks measured 2026-12-21; licence: MIT (main repository and SDK; check each repository's own licence); latest release v1.60.1 (2027-01-01)

## AutoGPT

- Maker: Significant Gravitas
- Type: Hosted and self-hostable AI-agent platform: specialist AI Experts coordinated by Otto, plus a visual block workflow builder for repeatable agent workflows
- Reference: [AutoGPT reference](../../agents/autogpt/README.md) (933 files, 80 skills)
- Pricing snapshot: Self-hosted: $0 software cost to run yourself — you supply infrastructure and model access and pay those costs (checked 2027-01-02)
- Documented limits: Approval caution: Experts can act through connected apps — set per-Expert account access and spending caps before scheduling anything unattended
- GitHub: https://github.com/Significant-Gravitas/AutoGPT — 188,881 stars and 45,740 forks measured 2027-01-02; split licence: autogpt_platform/ under Polyform Shield, classic/ and the rest under MIT; latest platform release tags remain beta (exact latest NOT VERIFIED)

## Cost note

Compare the dated pricing snapshots above and confirm on official pages before paying; free tiers and usage caps change quietly.

## Decide in one week

Run the same five real tasks on both, score completion and corrections, test data export/deletion, and keep the one whose documented limits fit your volume. See [use-case guides](../../guides/choose-agent/README.md).
