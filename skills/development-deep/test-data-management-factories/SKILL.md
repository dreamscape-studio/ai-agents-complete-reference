---
name: test-data-management-factories
description: "Use when: Tests depend on shared fragile database fixtures."
license: MIT
---

# Test Data Management Factories

Category: testing

## When to use

Tests depend on shared fragile database fixtures. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Domain entities
- Test layers
- Isolation needs

## Steps

1. Build factories with sensible defaults and overrides.
2. Create data per test; rollback or truncate between tests.
3. Use builders for complex aggregates with fluent API.
4. Seed reference data via migrations, not test fixtures.
5. Generate unique values to allow parallel execution.
6. Avoid production data copies with personal information.

## Outputs

- Isolated test data via factories.

## Limits and pitfalls

- Factories hiding required fields create unrealistic objects.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
