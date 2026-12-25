---
name: database-seed-data-environments
description: "Use when: Dev and staging data unrealistic or sensitive."
license: MIT
---

# Database Seed Data Environments

Category: devtools

## When to use

Dev and staging data unrealistic or sensitive. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Schema
- Data volume
- Privacy constraints

## Steps

1. Seed scripts idempotent and versioned with migrations.
2. Generate synthetic data with Faker seeded deterministically.
3. Mask production copies: hash emails, shift dates.
4. Reference data separate from demo scenario data.
5. Reset environment command one-step for developers.
6. Never seed production with test accounts.

## Outputs

- Realistic safe seed data per environment.

## Limits and pitfalls

- Synthetic data misses production edge-case distributions.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
