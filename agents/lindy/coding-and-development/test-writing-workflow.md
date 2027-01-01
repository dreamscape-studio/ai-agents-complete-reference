# Lindy — Test writing workflow (coding-and-development)

[Lindy overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Lindy

Lindy is hosted AI teammate / AI employee for individuals and teams, centred on Slack and connected work tools. This coding-and-development guide is written for that shape and ties directly to your daily brief for team work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current daily brief for team setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Write the failing test that proves the bug or missing behaviour first.
2. Cover the happy path, one boundary case and one failure case.
3. Run the full relevant suite, not only the new test.
4. Delete or fix flaky tests; a suite nobody trusts protects nothing.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: per-active-user billing grows quickly because anyone using Lindy in Slack takes a seat.

## Evidence of done

- The test writing workflow artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Per-active-user billing grows quickly because anyone using Lindy in Slack takes a seat
- No permanent free plan; free credits/trial last 7 days
- Monthly credits expire; heavy research/builds and premium models drain the pool
- Vendor claims are documented claims, not independent tests.
