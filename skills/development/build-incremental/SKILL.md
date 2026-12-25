---
name: build-incremental
description: "Use when: Implementing a feature in progressive, verified increments instead of one large unverified change."
license: MIT
---

# Build Incremental

- Source: mostafa-drz/claude-skills (`build-incremental`)
- Author: mostafa-drz
- Licence: MIT
- Source URL: https://github.com/mostafa-drz/claude-skills
- Adaptation: Clean English adaptation of the source skill for this reference collection; attribution and licence preserved. Consult the source repository for the original text and any bundled references or scripts.

## When to use

Implementing a feature in progressive, verified increments instead of one large unverified change.

## Inputs

Goal/spec, repository, toolchain commands, acceptance criteria.

## Steps

1. Detect the project's real build, typecheck, lint, and test commands from its files; do not guess.
2. Split the work into small units that each leave the tree buildable.
3. Implement one unit, run its checks, fix failures, and only then move on.
4. Keep commits semantic and scoped to one concern when committing is authorized.
5. Re-read the spec after each increment to catch drift before it compounds.
6. Finish with the full relevant check suite and a summary mapping criteria to evidence.

## Outputs

Working increments, check results per increment, commit list if authorized, and criteria-to-evidence summary.

## Limits and pitfalls

Do not commit or push without authorization. A green subset is not proof the whole suite passes; say exactly what ran.
