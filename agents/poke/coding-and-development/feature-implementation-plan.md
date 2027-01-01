# Poke — Feature implementation plan (coding-and-development)

[Poke overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Poke

Poke is hosted messaging-native personal assistant; no separate app required for the core experience. This coding-and-development guide is written for that shape and ties directly to your forwarded message triage work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current forwarded message triage setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Write the user-visible outcome and what is explicitly out of scope.
2. List files to touch, data changes and migration or rollback needs.
3. Split the work into reviewable slices, each testable on its own.
4. Name risks and unknowns, and prototype the riskiest slice first.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: free/Pro allowances are not published as exact numeric quotas; after the allowance Poke continues in a lighter/slower mode.

## Evidence of done

- The feature implementation plan artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Free/Pro allowances are not published as exact numeric quotas; after the allowance Poke continues in a lighter/slower mode
- Proactive/background automation value is mainly on paid plans
- Ultra is expensive and human-task expenses/top-ups can add cost
- Vendor claims are documented claims, not independent tests.
