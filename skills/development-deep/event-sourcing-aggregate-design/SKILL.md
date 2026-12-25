---
name: event-sourcing-aggregate-design
description: "Use when: Event-sourced aggregate design for audit-heavy domain."
license: MIT
---

# Event Sourcing Aggregate Design

Category: backend

## When to use

Event-sourced aggregate design for audit-heavy domain. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Domain events
- Consistency boundaries
- Read models

## Steps

1. Define aggregate boundary around invariant enforcement.
2. Events as past-tense facts with schema versioning.
3. Rebuild state by folding events; snapshot long streams.
4. Project read models asynchronously with idempotent handlers.
5. Handle eventual consistency in UI explicitly.
6. Test aggregate by given events, when command, then events.

## Outputs

- Event-sourced aggregate with projections.

## Limits and pitfalls

- Event sourcing everywhere is overkill; apply where audit matters.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
