# Gemini Spark vs Leon

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Gemini Spark

- Maker: Google
- Type: Managed cloud personal agent inside the Gemini app (mobile, Mac, web)
- Reference: [Gemini Spark reference](../../agents/gemini-spark/README.md) (801 files, 80 skills)
- Pricing snapshot: Tasks in Gemini (successor to Gemini Spark) is free of charge; Google stated on 2026-12-14 that everyday tasks were already free in 190+ countries (checked 2026-12-29); Available everywhere Gemini Apps are supported except the EEA, Nigeria, Switzerland, and the UK; 18+, personal Google Account, History on; work/school accounts not supported; Optional US Google AI subscriptions raise Tasks access: AI Plus $4.99/month, AI Pro $19.99/month, AI Ultra 5x $99.99/month, AI Ultra 20x $199.99/month
- Documented limits: Up to 15 tasks running at a given time; a schedule will not run while 15 are already running.; Compute-based usage limits factor in prompt complexity, features used, and chat length; limits refresh every five hours until a weekly cap (May 2026 subscription post) and increase with higher subscriptions.
- GitHub: No official public product repository found as of 2026-12-25; no star count claimed

## Leon

- Maker: Louis Grenard (@grenlouis), started 2017, first open-source release 2019
- Type: Open-source, self-hosted personal AI assistant with its own agent loop (MIT)
- Reference: [Leon reference](../../agents/leon/README.md) (801 files, 80 skills)
- Pricing snapshot: Leon software: $0, open source under MIT; Hosted Leon subscription: none verified; NOT VERIFIED as a current commercial offering; Owner costs: optional remote-model API fees, electricity/hosting and hardware
- Documented limits: Leon Desktop 2.0 is explicitly pre-alpha; interfaces and behaviour may change; New 2.0 documentation is still being written; older guides mostly describe the previous version
- GitHub: Official repository leon-ai/leon: 17,803 stars, 1,510 forks, measured 2026-12-30 via GitHub API

## Cost note

Compare the dated pricing snapshots above and confirm on official pages before paying; free tiers and usage caps change quietly.

## Decide in one week

Run the same five real tasks on both, score completion and corrections, test data export/deletion, and keep the one whose documented limits fit your volume. See [use-case guides](../../guides/choose-agent/README.md).
