# nanolize (NVIDIA NVlabs) — ecosystem reference

Checked 2026-12-26. Licence/source verification: root LICENSE file read directly (Apache License 2.0, NVIDIA copyright); star count NOT VERIFIED (GitHub API rate limit).
Original summary; no upstream code copied. Product names belong to their
owners; no affiliation or endorsement is implied.

## What it is

A harness that has the coding agent you already use rewrite a repository from scratch into a smaller 'nano' version, preserving the behaviours you select and verifying them against frozen checks the writer cannot see.

- Category: Agent tools
- Source: https://github.com/NVlabs/nanolize
- Licence: Apache-2.0

## Why it matters for agent builders

- Runtime plus agent plugin and an MCP server; needs Python 3.11+, Git and a logged-in coding agent.
- Behaviour selection first: you choose what must be preserved before the rewrite starts.
- Published nano rewrites let you diff the approach before trusting it on your own code.

## Limits and honest caveats

Runs are long and token-hungry, and passing frozen checks is not proof of full equivalence. A nano rewrite of someone else's project still carries the original project's licence. Very new (December 2026): pin a commit, there is no stable release line yet - NOT VERIFIED beyond the repository state at check time.

## Attribution

Facts above summarise the official source at https://github.com/NVlabs/nanolize (Apache-2.0).
This page is original text under this repository's MIT licence.
