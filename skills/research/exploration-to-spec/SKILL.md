---
name: exploration-to-spec
description: "Use when: Turning an exploration conversation, architecture discussion, or codebase analysis into a structured technical specification."
license: MIT
---

# Exploration to Specification

- Source: mostafa-drz/claude-skills (`exploration-to-spec`)
- Author: mostafa-drz
- Licence: MIT
- Source URL: https://github.com/mostafa-drz/claude-skills
- Adaptation: Clean English adaptation of the source skill for this reference collection; attribution and licence preserved. Consult the source repository for the original text and any bundled references or scripts.

## When to use

Turning an exploration conversation, architecture discussion, or codebase analysis into a structured technical specification.

## Inputs

Exploration notes/conversation, constraints, decisions already made, open questions.

## Steps

1. Extract goals, non-goals, constraints, and decisions; separate settled points from speculation.
2. Define scope, interfaces, data model, and failure behavior in testable language.
3. List alternatives considered and why each was rejected.
4. Write acceptance criteria that can be verified, plus risks and open questions with owners.
5. Mark every assumption explicitly so implementers do not mistake it for a decision.

## Outputs

Technical specification with scope, interfaces, acceptance criteria, alternatives, risks, and open questions.

## Limits and pitfalls

Do not silently invent requirements. Unresolved questions stay visible instead of being papered over.
