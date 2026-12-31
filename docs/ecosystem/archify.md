# Archify agent skill — ecosystem reference

Checked 2026-12-31. Licence/source verification: root LICENSE file read directly (Apache License 2.0; historical MIT grants preserved in LICENSE-MIT, current source Apache-2.0), 115,997 stars at check time via GitHub API.
Original summary; no upstream code copied. Product names belong to their
owners; no affiliation or endorsement is implied.

## What it is

An agent skill for coding agents that turns an idea, document or codebase into a validated, standalone interactive HTML diagram (architecture, flow, sequence and other types) plus one-page explainers.

- Category: Agent skills
- Source: https://github.com/tt-a1i/archify
- Licence: Apache-2.0

## Why it matters for agent builders

- The agent writes a typed JSON specification; a bundled renderer validates and compiles it, so layout is deterministic rather than model-drawn.
- Output is one self-contained HTML file that works offline and can be shared as-is.
- Installs into skill-capable agents (the Agent Skills format this repo also uses).

## Limits and honest caveats

Skill quality depends on the host agent reading the codebase correctly; a validated diagram can still describe the wrong system. Review the specification, not just the picture. Similar-named commercial services are unrelated - use only the official repository.

## Attribution

Facts above summarise the official source at https://github.com/tt-a1i/archify (Apache-2.0).
This page is original text under this repository's MIT licence.
