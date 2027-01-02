# OpenHands coding-agent platform (All Hands AI) — ecosystem reference

Checked 2027-01-02 against official/public sources. Licence/source verification: MIT. Original summary; no upstream code copied. Product names belong to their owners; no affiliation or endorsement is implied.

## What it is

OpenHands is an open-source platform for running AI coding agents on real engineering work: the agent edits code, runs commands and tests in a sandboxed workspace, and can open pull requests from issues. It began in March 2024 as OpenDevin and is made by All Hands AI. The open-source Agent Canvas workspace and the Software Agent SDK are MIT-licensed and self-hostable with your own model keys; OpenHands Cloud is a free hosted single-user option, and Teams/Enterprise add self-hosted multi-user governance. Checked 2027-01-02; unconfirmed claims are marked NOT VERIFIED.

- Category: Agent harnesses
- Source: https://www.openhands.dev/pricing
- Licence: MIT

## Why it matters for agent builders

- A documented reference point when choosing between hosted, self-hosted and framework routes.
- Patterns for approval gates, cost ceilings and export paths that transfer to other agents.
- Comparison material against the other references in this repository.

## Limits and honest caveats

- Approval caution: the agent runs code and shell commands in its sandbox — review diffs and test results before merging, and never give it production credentials
- Free software, paid inference: model calls are billed to your own provider keys, and long autonomous runs can consume large token budgets
- Self-hosting means you own updates, backups, sandbox isolation and key storage; the open tier has no managed safety net
- Licence scope: MIT covers the main repository and SDK; enterprise components carry separate terms — check each repository before redistributing
- Cloud conversation limits and exact session caps are NOT VERIFIED here; confirm on the official pricing page before relying on them

Feature claims are documented claims from official sources, not verified against a running deployment here. Re-check pricing and limits at adoption time.

## Attribution

Facts above summarise the official sources linked in [agents/openhands/sources.md](../../agents/openhands/sources.md).
This page is original text under this repository's MIT licence.
