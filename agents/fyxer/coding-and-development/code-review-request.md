# Fyxer — Code review request (coding-and-development)

[Fyxer overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Fyxer

Fyxer is hosted AI assistant across email, chat, calendar, and meetings; works inside Gmail/Outlook rather than replacing them. This coding-and-development guide is written for that shape and ties directly to your consultant engagement spaces work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current consultant engagement spaces setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Keep the diff small and single-purpose; split unrelated changes out.
2. Explain why the change exists, not only what it does.
3. Point reviewers to the riskiest lines and the tests that cover them.
4. Never merge generated or unread code; a human reads every line first.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: shared/group mailboxes (info@, sales@, Microsoft 365 shared mailboxes, Google Groups) are not supported; it connects to one person's inbox and calendar.

## Evidence of done

- The code review request artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Shared/group mailboxes (info@, sales@, Microsoft 365 shared mailboxes, Google Groups) are not supported; it connects to one person's inbox and calendar
- Free plan has no reply drafting and no inbox sorting; usage is metered in credits on every plan
- Paid prices are material: Pro $49/person/month ($37 billed annually), Team $99 ($64 annually) on 2026-12-25
- Vendor claims are documented claims, not independent tests.
