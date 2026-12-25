---
name: saga-distributed-transaction
description: "Use when: Multi-service workflow needs compensation on failure."
license: MIT
---

# Saga Distributed Transaction

Category: backend

## When to use

Multi-service workflow needs compensation on failure. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Steps
- Compensations
- Consistency requirements

## Steps

1. Model saga steps with compensating actions per step.
2. Orchestrate centrally when flow visibility matters.
3. Make each step idempotent and retryable.
4. Record saga state durably before each step executes.
5. Define timeouts and escalation for stuck sagas.
6. Test failure injection at every step boundary.

## Outputs

- Compensating workflow with stuck-saga handling.

## Limits and pitfalls

- Sagas give eventual consistency; users may see intermediate states.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
