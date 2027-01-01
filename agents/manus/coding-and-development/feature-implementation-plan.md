# Manus — Feature implementation plan (coding-and-development)

[Manus overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Manus

Manus is hosted general-purpose autonomous task agent with cloud computer/sandbox, desktop app and API. This coding-and-development guide is written for that shape and ties directly to your database cleaning work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current database cleaning setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Write the user-visible outcome and what is explicitly out of scope.
2. List files to touch, data changes and migration or rollback needs.
3. Split the work into reviewable slices, each testable on its own.
4. Name risks and unknowns, and prototype the riskiest slice first.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: credit system with no fixed published per-task price; cost predictability is weak.

## Evidence of done

- The feature implementation plan artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Credit system with no fixed published per-task price; cost predictability is weak
- Free tier uses a lighter model with low concurrency/automation caps
- 2026 ownership disruption, including a reported data backup/deletion window during the Meta unwind — continuity risk
- Vendor claims are documented claims, not independent tests.
