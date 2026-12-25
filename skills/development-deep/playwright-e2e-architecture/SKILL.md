---
name: playwright-e2e-architecture
description: "Use when: Playwright tests flaky and slow in CI."
license: MIT
---

# Playwright E2E Architecture

Category: testing

## When to use

Playwright tests flaky and slow in CI. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- App flows
- Browsers
- Ci resources

## Steps

1. Use role-based locators getByRole over CSS selectors.
2. Isolate tests with fresh context and seeded data via API.
3. Mock third-party services with route interception.
4. Shard across CI workers and merge blob reports.
5. Trace on first retry; upload artifacts on failure.
6. Avoid waitForTimeout; rely on web-first assertions.

## Outputs

- Stable Playwright suite with trace debugging.

## Limits and pitfalls

- E2E tests cannot cover everything; push checks down pyramid.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
