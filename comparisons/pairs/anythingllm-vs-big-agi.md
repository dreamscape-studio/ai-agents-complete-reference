# AnythingLLM vs Big-AGI

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2027-01-02 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## AnythingLLM

- Maker: Mintplex Labs
- Type: A local-first, open-source AI workspace for document chat, retrieval-augmented generation, and agents across desktop, self-hosted, and managed-cloud deployments
- Reference: [AnythingLLM reference](../../agents/anythingllm/README.md) (933 files, 80 skills)
- Pricing snapshot: Snapshot checked 2026-12-28: AnythingLLM Desktop for macOS, Windows, and Linux is free, and the MIT-licensed Docker edition is free to self-host, excluding infrastructure and any external model costs
- Documented limits: Hosted Cloud has no built-in LLM and requires a connected local runtime or a cloud-provider API key
- GitHub: Mintplex-Labs/anything-llm measured on 2026-12-31: 69,816 stars, 7,981 forks, MIT License

## Big-AGI

- Maker: Big-AGI (enricoros)
- Type: Open-source multi-model AI workspace for experts: switch models mid-chat with your own API keys or local servers, compare models side by side in Beam, and self-host or use the hosted free/Pro tiers
- Reference: [Big-AGI reference](../../agents/big-agi/README.md) (933 files, 80 skills)
- Pricing snapshot: Big-AGI Open (self-host): $0 software cost under MIT — you pay only for your infrastructure and model API usage
- Documented limits: Approval caution: before self-hosting for a team, update to v2.2.0 or later and rotate any server-side vendor keys used on versions before 2.1.2, per the project's own security advisory GHSA-ch4v-7g48-395f
- GitHub: https://github.com/enricoros/big-AGI — 7,193 stars and 1,614 forks, measured 2027-01-01; licence: MIT; latest release v2.2.0 (2026-12-23). Vendor model counts vary between the repo description and README, so the exact supported-model count is NOT VERIFIED here

## Cost note

Compare the dated pricing snapshots above and confirm on official pages before paying; free tiers and usage caps change quietly.

## Decide in one week

Run the same five real tasks on both, score completion and corrections, test data export/deletion, and keep the one whose documented limits fit your volume. See [use-case guides](../../guides/choose-agent/README.md).
