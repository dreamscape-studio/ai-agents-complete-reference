---
name: e2e-test-design
description: "Use when: Critical user journeys need proof through the real interface."
license: MIT
---

# E2e Test Design

## When to use

Critical user journeys need proof through the real interface.

## Inputs

Top journeys by revenue/risk; staging; test accounts.

## Steps

1. Pick few money/safety journeys, not every screen
2. Drive UI by accessible roles/labels, not CSS paths
3. Seed state via API for fast known starts
4. Assert user-visible outcomes; capture traces on failure
5. Budget runtime/flakiness; set quarantine policy upfront

## Output

Small stable journey suite with failure artifacts.

## Quality checks

- Critical paths only
- user-facing selectors
- artifacts automatic

## Limits

No logic coverage via e2e; push cases to unit level.
