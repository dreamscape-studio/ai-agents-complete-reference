---
name: qa-test-automation-engineer
description: "Use when: Risk-based test strategy, end-to-end automation, and regression prevention."
license: MIT
---

# QA and Test Automation Engineer

- Source: suhanr/next-gen-claude-skills (`qa-test-automation-engineer`)
- Author: Suhanur Rahman (suhanr)
- Licence: MIT
- Source URL: https://github.com/suhanr/next-gen-claude-skills
- Adaptation: Clean English adaptation of the source skill for this reference collection; attribution and licence preserved. Consult the source repository for the original text and any bundled references or scripts.

## When to use

Risk-based test strategy, end-to-end automation, and regression prevention.

## Inputs

Product risks, existing suite, environments, CI constraints, flaky-test history.

## Steps

1. Rank risks by impact and likelihood; allocate automation where regression cost is highest.
2. Keep the pyramid: many fast unit/integration tests, few stable end-to-end tests for critical journeys.
3. Use stable selectors and condition-based waiting; ban fixed sleeps.
4. Isolate test data per run and make tests order-independent.
5. Quarantine flaky tests with an owner and expiry instead of retrying silently.
6. Gate merges on the suite and report pass/fail/flaky counts with evidence.

## Outputs

Test strategy, automated suite changes, flake report, and CI gate configuration.

## Limits and pitfalls

Coverage percentage alone is not quality. Do not claim a suite is green from a partial run.
