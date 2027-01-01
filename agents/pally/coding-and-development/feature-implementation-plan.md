# Pally — Feature implementation plan (coding-and-development)

[Pally overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Pally

Pally is closed cloud assistant inside existing messaging apps; optional cloud Mac. This coding-and-development guide is written for that shape and ties directly to your exit and export work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current exit and export setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Write the user-visible outcome and what is explicitly out of scope.
2. List files to touch, data changes and migration or rollback needs.
3. Split the work into reviewable slices, each testable on its own.
4. Name risks and unknowns, and prototype the riskiest slice first.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: numerical usage limit is unpublished.

## Evidence of done

- The feature implementation plan artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Numerical usage limit is unpublished
- Privacy policy states data may train/evaluate Pally models unless you opt out (Google data excluded from generalised training)
- Connecting WhatsApp, iMessage, email, banking and saved logins is extensive exposure
- Vendor claims are documented claims, not independent tests.
