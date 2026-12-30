# Hark Pro vs Jan

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Hark Pro

- Maker: Hark (legal name reported as Hark Labs, Inc. — NOT VERIFIED from official pages checked)
- Type: Closed cloud personal-agent app with a cloud computer-use agent (Handoff)
- Reference: [Hark Pro reference](../../agents/hark-pro/README.md) (801 files, 80 skills)
- Pricing snapshot: Hark Pro: $0/month, all features, unpublished usage cap; Hark Pro2: $20/month for 2x usage; Hark Pro3: $100/month for 10x usage
- Documented limits: Usage limits are described only as multiples, not concrete quotas; Work happens in Hark's cloud, not solely on your device
- GitHub: No official public product repository found as of 2026-12-25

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
