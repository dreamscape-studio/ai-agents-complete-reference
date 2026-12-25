---
name: test-write
description: "Use when: Designing tests that catch real regressions for new or changed behavior."
license: MIT
---

# Test Writing

- Source: khasky/agent-skills (`test-write`)
- Author: khasky
- Licence: MIT
- Source URL: https://github.com/khasky/agent-skills
- Adaptation: Clean English adaptation of the source skill for this reference collection; attribution and licence preserved. Consult the source repository for the original text and any bundled references or scripts.

## When to use

Designing tests that catch real regressions for new or changed behavior.

## Inputs

Behavior/spec, existing test suite and conventions, risk areas, runnable test command.

## Steps

1. List behaviors and failure modes, prioritizing money, data loss, auth, and boundary cases.
2. Choose the cheapest level that proves each behavior: unit, integration, or end-to-end.
3. Write tests around observable behavior, not implementation details; name them by scenario and expectation.
4. Include negative and boundary cases: empty, null, limits, duplicates, time zones, and permission denial.
5. Prove each new test can fail: break or revert the behavior and observe the failure.
6. Remove flakiness sources: real clocks, network, order dependence, and shared mutable state.
7. Run the targeted tests and then the relevant wider suite; report exact commands and results.

## Outputs

New/updated tests, coverage rationale by risk, fail-before proof, and run results.

## Limits and pitfalls

A test that cannot fail is filler. Do not mock the unit under test or assert only that code was called when behavior matters.
