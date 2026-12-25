---
name: architecture-diagramming
description: "Use when: System structure lives in heads; diagrams are stale or unreadable."
license: MIT
---

# Architecture Diagramming

## When to use

System structure lives in heads; diagrams are stale or unreadable.

## Inputs

Service inventory; data flows; audience needs.

## Steps

1. Choose diagram level: context, container, component
2. Show data flows and trust boundaries, not every class
3. Label protocols and sync/async nature of links
4. Keep source in version control as text where possible
5. Date and owner on diagram; review on architecture change

## Output

Layered diagrams with flows and boundaries.

## Quality checks

- Audience level matched
- boundaries marked
- source versioned

## Limits

One mega-diagram with everything communicates nothing.
