# Folk — Refactoring safely (coding-and-development)

[Folk overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Folk

Folk is hosted messaging-native personal agent with characters, memory, skills, and a private cloud computer / sandbox per account (some accounts, per privacy policy). This coding-and-development guide is written for that shape and ties directly to your comparison shopper work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current comparison shopper setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Confirm tests pass before touching structure, and note the baseline.
2. Change structure only; behaviour changes belong in a separate commit.
3. Refactor in small steps, running tests after each one.
4. Stop and revert the step if behaviour shifts unexpectedly.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: character/chat-first surface: task execution depth beyond chat is NOT VERIFIED.

## Evidence of done

- The refactoring safely artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Character/chat-first surface: task execution depth beyond chat is NOT VERIFIED
- Daily usage limits apply and may differ by region
- Anything not documented on official pages is NOT VERIFIED
- Vendor claims are documented claims, not independent tests.
