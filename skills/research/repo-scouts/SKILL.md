---
name: repo-scouts
description: "Use when: Exploring a codebase in parallel, read-only, with exact path and line evidence."
license: Apache-2.0
---

# Repository Scouts

- Source: victoralcazardev/skills (`repo-scouts`)
- Author: Victor Alcazar (victoralcazardev)
- Licence: Apache-2.0
- Source URL: https://github.com/victoralcazardev/skills
- Adaptation: Clean English adaptation of the source skill for this reference collection; attribution and licence preserved. Consult the source repository for the original text and any bundled references or scripts.

## When to use

Exploring a codebase in parallel, read-only, with exact path and line evidence.

## Inputs

Repository, questions to answer, areas to exclude, depth needed.

## Steps

1. Split exploration into non-overlapping questions: entry points, data flow, configuration, tests, risks.
2. Assign read-only scouts with explicit boundaries and required evidence format (path:line).
3. Require claims to cite exact files/lines; guesses must be labeled as inference.
4. Cross-check overlapping findings and resolve contradictions by reading the source.
5. Synthesize a map: structure, main flows, conventions, hotspots, and open questions.

## Outputs

Evidence-backed codebase map with path:line citations and open questions.

## Limits and pitfalls

Read-only: scouts must not edit, install, or run destructive commands. Line numbers must come from files actually read.
