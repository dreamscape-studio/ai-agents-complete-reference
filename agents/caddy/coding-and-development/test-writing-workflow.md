# Caddy — Test writing workflow (coding-and-development)

[Caddy overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Caddy

Caddy is hosted messaging assistant; optional iOS/Android management apps. This coding-and-development guide is written for that shape and ties directly to your booking with a spend ceiling work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current booking with a spend ceiling setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Write the failing test that proves the bug or missing behaviour first.
2. Cover the happy path, one boundary case and one failure case.
3. Run the full relevant suite, not only the new test.
4. Delete or fix flaky tests; a suite nobody trusts protects nothing.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: public-beta reliability: verify calendar changes, drafts and bookings before trusting them.

## Evidence of done

- The test writing workflow artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Public-beta reliability: verify calendar changes, drafts and bookings before trusting them
- Exact usage limits, paid tiers and regional/carrier availability are NOT VERIFIED from official pages checked
- Connecting Gmail, calendar, Slack, Linear, Notion and Drive concentrates sensitive context in one service
- Vendor claims are documented claims, not independent tests.
