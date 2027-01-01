# Doti — Refactoring safely (coding-and-development)

[Doti overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Doti

Doti is hosted, messaging-first personal AI agent; individual consumers, 18+. This coding-and-development guide is written for that shape and ties directly to your confirmation gate design work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current confirmation gate design setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Confirm tests pass before touching structure, and note the baseline.
2. Change structure only; behaviour changes belong in a separate commit.
3. Refactor in small steps, running tests after each one.
4. Stop and revert the step if behaviour shifts unexpectedly.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: 18 or older; individual consumers only..

## Evidence of done

- The refactoring safely artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- 18 or older; individual consumers only.
- Website capability depends on the site; logins, captchas, and site rules can
- Inbox/calendar features need a connected Google account.
- Vendor claims are documented claims, not independent tests.
