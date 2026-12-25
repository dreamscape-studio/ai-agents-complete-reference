---
name: monorepo-structure-design
description: "Use when: Multiple packages need shared tooling without chaos."
license: MIT
---

# Monorepo Structure Design

## When to use

Multiple packages need shared tooling without chaos.

## Inputs

Package inventory; build tools; team ownership.

## Steps

1. Define package boundaries and dependency rules
2. Shared tooling: lint, format, test, release conventions
3. Affected-only CI to keep feedback fast
4. Versioning strategy: unified vs independent per package
5. Code ownership per package path

## Output

Monorepo layout with affected-CI design.

## Quality checks

- Dependency rules enforced
- CI scales with change size
- ownership clear

## Limits

Monorepo without boundaries is a monolith with extra steps.
