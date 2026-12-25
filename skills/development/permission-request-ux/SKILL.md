---
name: permission-request-ux
description: "Use when: Runtime permissions denied because asked without context."
license: MIT
---

# Permission Request UX

## When to use

Runtime permissions denied because asked without context.

## Inputs

Permissions needed; feature entry points; platform rules.

## Steps

1. Ask at moment of feature use with rationale first
2. Provide degraded path when denied
3. Link to settings only after denial with explanation
4. Request minimal permission scope (approximate vs precise)
5. Track grant rates per prompt context

## Output

Permission flows with rationale and fallback.

## Quality checks

- Contextual asks
- degraded path works
- grant rates tracked

## Limits

Asking all permissions at launch maximizes denial.
