# Maverick — Feature implementation plan (coding-and-development)

[Maverick overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Maverick

Maverick is hosted messaging-native personal assistant; beta reported. This coding-and-development guide is written for that shape and ties directly to your follow up design work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current follow up design setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Write the user-visible outcome and what is explicitly out of scope.
2. List files to touch, data changes and migration or rollback needs.
3. Split the work into reviewable slices, each testable on its own.
4. Name risks and unknowns, and prototype the riskiest slice first.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: beta status, exact integration catalogue, country availability and free-tier allowances are NOT VERIFIED from a current official pricing page.

## Evidence of done

- The feature implementation plan artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Beta status, exact integration catalogue, country availability and free-tier allowances are NOT VERIFIED from a current official pricing page
- iMessage-first means Android users depend on the Telegram route; WhatsApp is NOT VERIFIED
- Approval prompts reduce, but do not remove, the risk of approving a wrong action quickly
- Vendor claims are documented claims, not independent tests.
