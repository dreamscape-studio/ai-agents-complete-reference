# Ohai — Refactoring safely (coding-and-development)

[Ohai overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Ohai

Ohai is household/family AI assistant; shared-calendar and task-coordination app. This coding-and-development guide is written for that shape and ties directly to your elder parent checkin coordination work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current elder parent checkin coordination setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Confirm tests pass before touching structure, and note the baseline.
2. Change structure only; behaviour changes belong in a separate commit.
3. Refactor in small steps, running tests after each one.
4. Stop and revert the step if behaviour shifts unexpectedly.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: shared household calendars and family task coordination are Premium features.

## Evidence of done

- The refactoring safely artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Shared household calendars and family task coordination are Premium features
- Pricing scales by number of people; no published annual discount found
- Exact free-tier limits and trial length unpublished on fetched pages
- Vendor claims are documented claims, not independent tests.
