---
name: code-explain
description: "Use when: Explaining how a codebase works: purpose, stack, structure, main flow, and where to start reading."
license: MIT
---

# Code Explain

- Source: khasky/agent-skills (`code-explain`)
- Author: khasky
- Licence: MIT
- Source URL: https://github.com/khasky/agent-skills
- Adaptation: Clean English adaptation of the source skill for this reference collection; attribution and licence preserved. Consult the source repository for the original text and any bundled references or scripts.

## When to use

Explaining how a codebase works: purpose, stack, structure, main flow, and where to start reading.

## Inputs

Repository or module, reader's level, specific questions.

## Steps

1. Identify purpose, stack, entry points, and top-level structure from the code itself.
2. Trace the main flow end to end through real files and functions.
3. Explain key abstractions and where state lives; cite files for every claim.
4. Give a reading order for a newcomer and name the riskiest or most fragile areas.
5. Separate observed facts from inference about intent.

## Outputs

One illustrated explanation: purpose, structure, main flow, reading order, cited claims.

## Limits and pitfalls

Do not describe code that was not read. Diagrams must match the actual dependency direction.
