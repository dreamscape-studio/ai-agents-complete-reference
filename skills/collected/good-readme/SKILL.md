---
name: good-readme
description: "Write or improve a README for an open-source project so a new reader quickly sees why it matters and how to start."
license: MIT
---

# Good Readme

- Source: evilmartians/agent-skills (skills/good-readme)
- Author: Evil Martians
- Licence: MIT
- Source URL: https://github.com/evilmartians/agent-skills/blob/HEAD/skills/good-readme/SKILL.md
- Adaptation: Clean English adaptation of the source skill for this reference collection; attribution and licence preserved. Consult the source repository for the original text and any bundled references, templates, or scripts (not copied here).

## When to use

Creating, rewriting, reviewing, or polishing a README or project page for a library, CLI, framework, or tool. Not for internal docs, API reference, or changelogs.

## Inputs

Repository contents, real install/run commands, supported platforms, licence, and any measured facts (size, benchmarks) with their source.

## Steps

1. Never invent facts: if a benchmark, size, platform, or differentiator is not in the repo or confirmed by the owner, ask or omit it.
2. Remove decorative badges; state any real fact a badge carried (version, build status) in text instead.
3. Open with the benefit and a one-paragraph description: what it is, who it is for, and why it exists — before any detail.
4. Follow with the smallest working example (install plus first successful use) as early as possible.
5. Then layer detail progressively: usage, options, comparison with alternatives only on verifiable differences, contributing, licence.
6. Check every command and link against the actual repository before delivering.

## Outputs

A README whose first screen answers what/why/how-to-start, with deeper sections below and no fabricated numbers.

## Limits and pitfalls

Do not promise popularity or stars. A README cannot fix a missing example or a broken install path; report those instead.
