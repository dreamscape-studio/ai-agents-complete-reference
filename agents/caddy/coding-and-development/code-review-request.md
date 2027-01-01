# Caddy — Code review request (coding-and-development)

[Caddy overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Caddy

Caddy is hosted messaging assistant; optional iOS/Android management apps. This coding-and-development guide is written for that shape and ties directly to your book club meeting coordination work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current book club meeting coordination setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Keep the diff small and single-purpose; split unrelated changes out.
2. Explain why the change exists, not only what it does.
3. Point reviewers to the riskiest lines and the tests that cover them.
4. Never merge generated or unread code; a human reads every line first.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: public-beta reliability: verify calendar changes, drafts and bookings before trusting them.

## Evidence of done

- The code review request artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Public-beta reliability: verify calendar changes, drafts and bookings before trusting them
- Exact usage limits, paid tiers and regional/carrier availability are NOT VERIFIED from official pages checked
- Connecting Gmail, calendar, Slack, Linear, Notion and Drive concentrates sensitive context in one service
- Vendor claims are documented claims, not independent tests.
