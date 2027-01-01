# Fyxer — Feature implementation plan (coding-and-development)

[Fyxer overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Fyxer

Fyxer is hosted AI assistant across email, chat, calendar, and meetings; works inside Gmail/Outlook rather than replacing them. This coding-and-development guide is written for that shape and ties directly to your chat question batching work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current chat question batching setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Write the user-visible outcome and what is explicitly out of scope.
2. List files to touch, data changes and migration or rollback needs.
3. Split the work into reviewable slices, each testable on its own.
4. Name risks and unknowns, and prototype the riskiest slice first.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: shared/group mailboxes (info@, sales@, Microsoft 365 shared mailboxes, Google Groups) are not supported; it connects to one person's inbox and calendar.

## Evidence of done

- The feature implementation plan artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Shared/group mailboxes (info@, sales@, Microsoft 365 shared mailboxes, Google Groups) are not supported; it connects to one person's inbox and calendar
- Free plan has no reply drafting and no inbox sorting; usage is metered in credits on every plan
- Paid prices are material: Pro $49/person/month ($37 billed annually), Team $99 ($64 annually) on 2026-12-25
- Vendor claims are documented claims, not independent tests.
