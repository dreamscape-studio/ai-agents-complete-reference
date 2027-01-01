# Fyxer — Merge and release checklist (coding-and-development)

[Fyxer overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Fyxer

Fyxer is hosted AI assistant across email, chat, calendar, and meetings; works inside Gmail/Outlook rather than replacing them. This coding-and-development guide is written for that shape and ties directly to your document analysis asks work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current document analysis asks setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Confirm review approval, green CI and no unresolved comments.
2. Check version bump, changelog entry and migration notes are present.
3. Verify no secrets, debug flags or licence-incompatible code slipped in.
4. Tag the release and keep a rollback path ready before announcing.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: shared/group mailboxes (info@, sales@, Microsoft 365 shared mailboxes, Google Groups) are not supported; it connects to one person's inbox and calendar.

## Evidence of done

- The merge and release checklist artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Shared/group mailboxes (info@, sales@, Microsoft 365 shared mailboxes, Google Groups) are not supported; it connects to one person's inbox and calendar
- Free plan has no reply drafting and no inbox sorting; usage is metered in credits on every plan
- Paid prices are material: Pro $49/person/month ($37 billed annually), Team $99 ($64 annually) on 2026-12-25
- Vendor claims are documented claims, not independent tests.
