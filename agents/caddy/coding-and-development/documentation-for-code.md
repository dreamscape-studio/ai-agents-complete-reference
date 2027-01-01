# Caddy — Documentation for code (coding-and-development)

[Caddy overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Caddy

Caddy is hosted messaging assistant; optional iOS/Android management apps. This coding-and-development guide is written for that shape and ties directly to your check in and travel day nudges work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current check in and travel day nudges setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Document how to build, run and test before documenting internals.
2. Show one worked example with real input and output.
3. Note configuration, limits and known failure modes explicitly.
4. Update docs in the same change as the code they describe.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: public-beta reliability: verify calendar changes, drafts and bookings before trusting them.

## Evidence of done

- The documentation for code artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Public-beta reliability: verify calendar changes, drafts and bookings before trusting them
- Exact usage limits, paid tiers and regional/carrier availability are NOT VERIFIED from official pages checked
- Connecting Gmail, calendar, Slack, Linear, Notion and Drive concentrates sensitive context in one service
- Vendor claims are documented claims, not independent tests.
