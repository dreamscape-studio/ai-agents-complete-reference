# Ohai — Code review request (coding-and-development)

[Ohai overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Ohai

Ohai is household/family AI assistant; shared-calendar and task-coordination app. This coding-and-development guide is written for that shape and ties directly to your document expiry tracking work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current document expiry tracking setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Keep the diff small and single-purpose; split unrelated changes out.
2. Explain why the change exists, not only what it does.
3. Point reviewers to the riskiest lines and the tests that cover them.
4. Never merge generated or unread code; a human reads every line first.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: shared household calendars and family task coordination are Premium features.

## Evidence of done

- The code review request artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Shared household calendars and family task coordination are Premium features
- Pricing scales by number of people; no published annual discount found
- Exact free-tier limits and trial length unpublished on fetched pages
- Vendor claims are documented claims, not independent tests.
