# Hark Pro — Feature implementation plan (coding-and-development)

[Hark Pro overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Hark Pro

Hark Pro is closed cloud personal-agent app with a cloud computer-use agent (Handoff). This coding-and-development guide is written for that shape and ties directly to your customer message drafting work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current customer message drafting setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Write the user-visible outcome and what is explicitly out of scope.
2. List files to touch, data changes and migration or rollback needs.
3. Split the work into reviewable slices, each testable on its own.
4. Name risks and unknowns, and prototype the riskiest slice first.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: usage limits are described only as multiples, not concrete quotas.

## Evidence of done

- The feature implementation plan artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Usage limits are described only as multiples, not concrete quotas
- Work happens in Hark's cloud, not solely on your device
- Credential, payment, email and calendar access is a large trust boundary
- Vendor claims are documented claims, not independent tests.
