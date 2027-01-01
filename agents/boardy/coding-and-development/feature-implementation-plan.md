# Boardy — Feature implementation plan (coding-and-development)

[Boardy overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Boardy

Boardy is closed AI introduction service reached by message, email, and optional call; no public product API found (NOT VERIFIED as a formal statement — no official API/SDK page was found on 2026-12-25). This coding-and-development guide is written for that shape and ties directly to your ask triage work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current ask triage setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Write the user-visible outcome and what is explicitly out of scope.
2. List files to touch, data changes and migration or rollback needs.
3. Split the work into reviewable slices, each testable on its own.
4. Name risks and unknowns, and prototype the riskiest slice first.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: you do not browse profiles or pick matches; Boardy decides fit, and the right person may not be in its network yet.

## Evidence of done

- The feature implementation plan artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- You do not browse profiles or pick matches; Boardy decides fit, and the right person may not be in its network yet
- Daily caps on new introductions; introductions to potential customers are capped per person and that cap does not reset (official FAQ). Exact cap numbers: NOT VERIFIED (not published on pages checked)
- Paid extras exist (for example a partner model for events); third-party reports of a paid Pro tier around $100/month were NOT VERIFIED on official pages checked — see [pricing-and-limits.md](../pricing-and-limits.md)
- Vendor claims are documented claims, not independent tests.
