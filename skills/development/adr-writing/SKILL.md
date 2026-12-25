---
name: adr-writing
description: "Use when: Architecture decisions are relitigated because rationale was never recorded."
license: MIT
---

# ADR Writing

## When to use

Architecture decisions are relitigated because rationale was never recorded.

## Inputs

Decision context; options considered; constraints.

## Steps

1. State context and forces, not just the choice
2. List options with tradeoffs honestly, including rejected
3. Record decision, consequences, and revisit triggers
4. Keep ADRs immutable; supersede with new records
5. Index ADRs where developers actually look

## Output

ADR capturing context, options, consequences.

## Quality checks

- Rejected options reasoned
- consequences explicit
- supersession path clear

## Limits

ADR written after implementation to justify it fools nobody.
