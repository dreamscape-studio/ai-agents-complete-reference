---
name: deep-documentation
description: "Create and maintain deep repository documentation that humans and LLMs can both navigate and trust."
license: MIT
---

# Deep Documentation

- Source: adamdroberts/agent-skills (deep-documentation)
- Author: adamdroberts
- Licence: MIT
- Source URL: https://github.com/adamdroberts/agent-skills/blob/HEAD/deep-documentation/SKILL.md
- Adaptation: Clean English adaptation of the source skill for this reference collection; attribution and licence preserved. Consult the source repository for the original text and any bundled references, templates, or scripts (not copied here).

## When to use

Comprehensive documentation, documentation refreshes, LLM-friendly docs (llms.txt/llms-full.txt), or doc synchronization after code changes — not a light README pass.

## Inputs

The real repository: code, config, routes, schemas, tests, existing docs, and changelog.

## Steps

1. Ground everything in the repo: read code/config/tests before writing; documentation is part of delivery, so docs change in the same task as behaviour.
2. Write operational, exact documentation, not vague marketing prose.
3. Layer it: overview for orientation, guides for workflows, reference for exact interfaces, internals for maintainers.
4. Use diagrams where architecture or business logic is easier to see than to read (request lifecycles, boundaries, state transitions, pipelines).
5. Treat LLM-facing indexes as first-class artefacts and keep them in sync with the human docs.
6. Update the changelog for meaningful changes; verify links, commands, and examples against the current tree.

## Outputs

Layered, repo-grounded documentation with working indexes and a current changelog.

## Limits and pitfalls

Coverage is not correctness: mark anything not verified against code as unverified rather than smoothing it over.
