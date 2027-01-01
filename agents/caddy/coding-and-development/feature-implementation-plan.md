# Caddy — Feature implementation plan (coding-and-development)

[Caddy overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Caddy

Caddy is hosted messaging assistant; optional iOS/Android management apps. This coding-and-development guide is written for that shape and ties directly to your birthday and occasion advance planning work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current birthday and occasion advance planning setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Write the user-visible outcome and what is explicitly out of scope.
2. List files to touch, data changes and migration or rollback needs.
3. Split the work into reviewable slices, each testable on its own.
4. Name risks and unknowns, and prototype the riskiest slice first.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: public-beta reliability: verify calendar changes, drafts and bookings before trusting them.

## Evidence of done

- The feature implementation plan artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Public-beta reliability: verify calendar changes, drafts and bookings before trusting them
- Exact usage limits, paid tiers and regional/carrier availability are NOT VERIFIED from official pages checked
- Connecting Gmail, calendar, Slack, Linear, Notion and Drive concentrates sensitive context in one service
- Vendor claims are documented claims, not independent tests.
