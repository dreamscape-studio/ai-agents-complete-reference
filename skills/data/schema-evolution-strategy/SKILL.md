---
name: schema-evolution-strategy
description: "Use when: Source schemas change; pipelines must not break silently."
license: MIT
---

# Schema Evolution Strategy

## When to use

Source schemas change; pipelines must not break silently.

## Inputs

Schema registry/contracts; consumers; change history.

## Steps

1. Classify changes: additive safe, renaming/removal breaking
2. Enforce compatibility checks in producer CI
3. Version schemas; support N and N-1 in consumers
4. Contract tests between producer and key consumers
5. Deprecation timeline communicated per breaking change

## Output

Schema evolution rules with compatibility gates.

## Quality checks

- Compatibility enforced
- dual-version support
- timelines communicated

## Limits

Producer renaming a field breaks every consumer at once.
