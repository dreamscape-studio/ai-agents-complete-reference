# Granola — Test writing workflow (coding-and-development)

[Granola overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Granola

Granola is bot-free AI notepad for meetings that transcribes device audio in the background, enhances your own rough notes, and lets you chat and search across meetings. This coding-and-development guide is written for that shape and ties directly to your in person meetings work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current in person meetings setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Write the failing test that proves the bug or missing behaviour first.
2. Cover the happy path, one boundary case and one failure case.
3. Run the full relevant suite, not only the new test.
4. Delete or fix flaky tests; a suite nobody trusts protects nothing.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: consent for transcription is your responsibility and varies by jurisdiction; notify participants.

## Evidence of done

- The test writing workflow artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Consent for transcription is your responsibility and varies by jurisdiction; notify participants
- Free Basic history is capped at 30 days; older notes need a paid plan
- Business is billed monthly only, per workspace seat; every active member is a seat
- Vendor claims are documented claims, not independent tests.
