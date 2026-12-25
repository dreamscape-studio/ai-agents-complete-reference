---
name: python-pytest-fixture-architecture
description: "Use when: Pytest fixtures have become a tangled global conftest."
license: MIT
---

# Python Pytest Fixture Architecture

Category: languages

## When to use

Pytest fixtures have become a tangled global conftest. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Test suite layout
- Shared resources
- Ci runtime

## Steps

1. Scope fixtures by cost: session for containers, function for mutable state.
2. Split conftest.py by directory so unit tests never import DB fixtures.
3. Replace autouse fixtures with explicit requests except for safety guards.
4. Use factory fixtures returning builders instead of fixed shared objects.
5. Mark slow fixtures and measure with --durations=20.
6. Use pytest-xdist only after fixtures are worker-safe with unique DB names.

## Outputs

- Layered fixtures with measured setup cost.

## Limits and pitfalls

- Session-scoped mutable fixtures cause order-dependent failures.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
