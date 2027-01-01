# Instinct — Code review request (coding-and-development)

[Instinct overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Instinct

Instinct is closed cloud personal assistant, text and phone first. This coding-and-development guide is written for that shape and ties directly to your dietary constraints booking work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current dietary constraints booking setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Keep the diff small and single-purpose; split unrelated changes out.
2. Explain why the change exists, not only what it does.
3. Point reviewers to the riskiest lines and the tests that cover them.
4. Never merge generated or unread code; a human reads every line first.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: access has been invite/waitlist controlled; general availability is NOT VERIFIED.

## Evidence of done

- The code review request artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Access has been invite/waitlist controlled; general availability is NOT VERIFIED
- WhatsApp access is restricted in many countries
- Future pricing is unpublished and may change
- Vendor claims are documented claims, not independent tests.
