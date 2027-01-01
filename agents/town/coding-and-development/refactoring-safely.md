# Town — Refactoring safely (coding-and-development)

[Town overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Town

Town is hosted work-focused personal assistant/agent, one per user, with team plans. This coding-and-development guide is written for that shape and ties directly to your investor metrics gathering work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current investor metrics gathering setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Confirm tests pass before touching structure, and note the baseline.
2. Change structure only; behaviour changes belong in a separate commit.
3. Refactor in small steps, running tests after each one.
4. Stop and revert the step if behaviour shifts unexpectedly.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: credit metering makes real monthly cost hard to predict; per-task credit cost is not published in sources checked.

## Evidence of done

- The refactoring safely artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Credit metering makes real monthly cost hard to predict; per-task credit cost is not published in sources checked
- Free tier is tightly capped; custom routines/triggers and assistant collaboration are paywalled
- Sign-in documented mainly via Google/Microsoft accounts
- Vendor claims are documented claims, not independent tests.
