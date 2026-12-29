# goose vs Open WebUI

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-29 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## goose

- Maker: Agentic AI Foundation (Linux Foundation); originally created by Block
- Type: Open-source local general-purpose AI agent with desktop app, CLI and API, MCP-native and model-agnostic
- Reference: [goose reference](../../agents/goose/README.md) (757 files, 80 skills)
- Pricing snapshot: goose software: $0 under Apache-2.0
- Documented limits: It can run real shell commands: wrong approvals can damage files or leak data; review before allowing
- GitHub: aaif-goose/goose (Apache-2.0): 58,336 stars, 6,857 forks, measured 2026-12-29 via GitHub API

## Open WebUI

- Maker: Open WebUI Inc. (project created by Timothy Jaeryang Baek)
- Type: Self-hosted AI assistant platform and chat interface for local and cloud models, with knowledge bases, tools and multi-user controls
- Reference: [Open WebUI reference](../../agents/open-webui/README.md) (757 files, 80 skills)
- Pricing snapshot: Self-hosted standard use: $0 — free for unlimited end users with original Open WebUI branding intact; you pay only for your server and any model APIs you connect
- Documented limits: Not OSI open source since v0.6.6: the branding clause restricts rebranding above 50 users without an enterprise licence; do not describe it as plain BSD-3 or MIT
- GitHub: https://github.com/open-webui/open-webui — 162,387 stars and 23,520 forks, measured 2026-12-29; licence: Open WebUI License: BSD-3-Clause plus a branding clause (source-available, not OSI-approved open source; GitHub API licence NOASSERTION, measured 2026-12-29). Code up to v0.6.5 remains BSD-3-Clause

## Cost note

Compare the dated pricing snapshots above and confirm on official pages before paying; free tiers and usage caps change quietly.

## Decide in one week

Run the same five real tasks on both, score completion and corrections, test data export/deletion, and keep the one whose documented limits fit your volume. See [use-case guides](../../guides/choose-agent/README.md).
