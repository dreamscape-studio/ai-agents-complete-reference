---
name: mutation-testing-stryker
description: "Use when: High coverage but tests assert nothing meaningful."
license: MIT
---

# Mutation Testing Stryker

Category: testing

## When to use

High coverage but tests assert nothing meaningful. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Codebase
- Test suite speed
- Mutation score

## Steps

1. Run Stryker on critical modules first, not whole repo.
2. Kill surviving mutants by strengthening assertions.
3. Exclude generated and trivial code from mutation scope.
4. Track mutation score trend in CI with thresholds.
5. Use incremental mode to mutate only changed files.
6. Review equivalent mutants and document suppressions.

## Outputs

- Mutation score evidencing test effectiveness.

## Limits and pitfalls

- Mutation testing is slow; scope to high-value code.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
