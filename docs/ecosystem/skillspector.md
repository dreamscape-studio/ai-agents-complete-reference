# SkillSpector skill security scanner (NVIDIA) — ecosystem reference

Checked 2026-12-26. Licence/source verification: root LICENSE file read directly (Apache License 2.0); star count NOT VERIFIED (GitHub API rate limit).
Original summary; no upstream code copied. Product names belong to their
owners; no affiliation or endorsement is implied.

## What it is

A security scanner for agent skills: it statically analyses SKILL.md-style packages for risky patterns (prompt injection, excessive permissions, suspicious downloads, credential access) before you install them into an agent.

- Category: Dev tools
- Source: https://github.com/NVIDIA/SkillSpector
- Licence: Apache-2.0

## Why it matters for agent builders

- Static analysis mode runs without calling an LLM, so scanning itself leaks nothing.
- Fits this repo's rule that collected skills are licence- and source-checked before adoption - scanning is the security half of that gate.
- Reports findings per skill so a reviewer can accept, fix or reject with reasons.

## Limits and honest caveats

A scanner finds known patterns, not intent: a clean report is not proof a skill is safe. Keep human review, least-privilege permissions and sandboxed first runs.

## Attribution

Facts above summarise the official source at https://github.com/NVIDIA/SkillSpector (Apache-2.0).
This page is original text under this repository's MIT licence.
