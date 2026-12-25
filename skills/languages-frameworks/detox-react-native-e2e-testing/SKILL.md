---
name: detox-react-native-e2e-testing
description: "Use when: testing with Detox React Native E2E Testing, using gray-box synchronization, matchers, and device configs."
license: MIT
---

# Detox React Native E2E Testing

Category: languages-frameworks

## When to use

Testing with Detox React Native E2E Testing, using gray-box synchronization, matchers, and device configs.

## Inputs

Codebase and stack, critical user flows, CI environment, and current coverage or failure pain points.

## Steps

1. Install and configure Detox React Native E2E Testing so tests run with one command locally and in CI identically.
2. Start with the highest-risk flows using gray-box synchronization, matchers, and device configs; a few meaningful tests beat hundreds of trivial ones.
3. Make tests independent and deterministic: control time, randomness, network, and test data.
4. Name tests by behavior and expected outcome so failures explain themselves.
5. Run the suite in CI on every change and treat flaky tests as bugs to fix or quarantine immediately.
6. Report coverage as a guide, and review which critical paths remain untested rather than chasing a percentage.

## Outputs

A deterministic test suite running in CI, covering critical flows with readable failures.

## Limits and pitfalls

Flaky or slow suites get ignored: keep tests isolated, avoid sleeps in favor of conditions, and never assert on implementation details that change with refactors.
