---
name: state-management-choice
description: "Use when: Frontend state is tangled; local vs global vs server state confused."
license: MIT
---

# State Management Choice

## When to use

Frontend state is tangled; local vs global vs server state confused.

## Inputs

State inventory; data sources; team familiarity.

## Steps

1. Classify state: server cache, URL, local UI, global client
2. Keep server state in a data-fetching cache, not hand-rolled store
3. Lift state only as high as shared need requires
4. Choose simplest tool covering the global remainder
5. Define invalidation/refetch rules per data type

## Output

State architecture with classification per datum.

## Quality checks

- Server state not duplicated in client store
- URL holds shareable state
- tool justified

## Limits

Global store for everything creates coupling, not clarity.
