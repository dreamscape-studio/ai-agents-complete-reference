---
name: domain-modeling-session
description: "Use when: Business rules are scattered; domain language differs per team."
license: MIT
---

# Domain Modeling Session

## When to use

Business rules are scattered; domain language differs per team.

## Inputs

Domain experts; existing code terms; key workflows.

## Steps

1. Build glossary with experts; enforce terms in code
2. Map aggregates and invariants they protect
3. Event-storm key workflows to find boundaries
4. Identify rules currently enforced nowhere
5. Record model decisions as ADRs

## Output

Glossary, aggregate map, invariant list.

## Quality checks

- Terms match expert language
- invariants assigned owners
- gaps listed

## Limits

Modeling without domain experts produces developer fiction.
