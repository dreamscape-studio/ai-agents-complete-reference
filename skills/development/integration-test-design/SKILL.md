---
name: integration-test-design
description: "Use when: Components pass alone but fail at database/queue/HTTP seams."
license: MIT
---

# Integration Test Design

## When to use

Components pass alone but fail at database/queue/HTTP seams.

## Inputs

Boundaries; test environment; contracts.

## Steps

1. Choose smallest real seam to test
2. Seed via public APIs/factories, not drifting hand rows
3. Isolate via transactions/schemas/namespaces for parallelism
4. Assert outcomes incl. side effects like emitted events
5. Keep count small, focused on seam risks

## Output

Seam tests with real collaborators.

## Quality checks

- Order-independent
- cleanup verified
- failures point at seam

## Limits

Do not rebuild whole system per test; that is e2e cost.
