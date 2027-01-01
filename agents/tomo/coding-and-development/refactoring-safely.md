# Tomo — Refactoring safely (coding-and-development)

[Tomo overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Tomo

Tomo is closed cloud personal AI in iMessage/texts plus companion iOS app. This coding-and-development guide is written for that shape and ties directly to your meal photo logging work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current meal photo logging setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Confirm tests pass before touching structure, and note the baseline.
2. Change structure only; behaviour changes belong in a separate commit.
3. Refactor in small steps, running tests after each one.
4. Stop and revert the step if behaviour shifts unexpectedly.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: base plan starts at $19.99/month and pricing may vary by user; exact messaging limits NOT VERIFIED.

## Evidence of done

- The refactoring safely artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Base plan starts at $19.99/month and pricing may vary by user; exact messaging limits NOT VERIFIED
- Free tier details conflict across secondary sources; NOT VERIFIED from official pages read
- iMessage/iOS-centred; Android app and WhatsApp NOT VERIFIED
- Vendor claims are documented claims, not independent tests.
