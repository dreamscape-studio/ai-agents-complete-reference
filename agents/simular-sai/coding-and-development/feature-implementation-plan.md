# Simular Sai — Feature implementation plan (coding-and-development)

[Simular Sai overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Simular Sai

Simular Sai is hosted computer-use agent / autonomous computer, plus Sai API for developers. This coding-and-development guide is written for that shape and ties directly to your event registration processing work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current event registration processing setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Write the user-visible outcome and what is explicitly out of scope.
2. List files to touch, data changes and migration or rollback needs.
3. Split the work into reviewable slices, each testable on its own.
4. Name risks and unknowns, and prototype the riskiest slice first.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: vendor benchmark and efficiency figures are vendor-reported, not independently verified here.

## Evidence of done

- The feature implementation plan artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Vendor benchmark and efficiency figures are vendor-reported, not independently verified here
- Computer-use agents can act in real accounts: approval gates are essential
- Anything not documented on official pages is NOT VERIFIED
- Vendor claims are documented claims, not independent tests.
