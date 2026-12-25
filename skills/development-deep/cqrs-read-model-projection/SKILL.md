---
name: cqrs-read-model-projection
description: "Use when: CQRS read models lag or diverge from writes."
license: MIT
---

# Cqrs Read Model Projection

Category: backend

## When to use

CQRS read models lag or diverge from writes. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Event stream
- Query needs
- Rebuild process

## Steps

1. Project into denormalised tables shaped per query.
2. Track projection checkpoint offset transactionally.
3. Make handlers idempotent with event ID dedupe.
4. Rebuild projections from scratch in staging to verify.
5. Monitor projection lag as operational metric.
6. Version projection schema for rebuild migrations.

## Outputs

- Rebuildable projections with lag monitoring.

## Limits and pitfalls

- Dual writes without outbox pattern diverge under failure.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
