# Fyxer — Dependency upgrade check (coding-and-development)

[Fyxer overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Fyxer

Fyxer is hosted AI assistant across email, chat, calendar, and meetings; works inside Gmail/Outlook rather than replacing them. This coding-and-development guide is written for that shape and ties directly to your deep research asks work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current deep research asks setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Read the changelog for breaking changes before upgrading.
2. Check the licence of the new version and any new transitive packages.
3. Upgrade one dependency at a time and run the full test suite.
4. Pin exact versions and record why the upgrade was accepted.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: shared/group mailboxes (info@, sales@, Microsoft 365 shared mailboxes, Google Groups) are not supported; it connects to one person's inbox and calendar.

## Evidence of done

- The dependency upgrade check artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Shared/group mailboxes (info@, sales@, Microsoft 365 shared mailboxes, Google Groups) are not supported; it connects to one person's inbox and calendar
- Free plan has no reply drafting and no inbox sorting; usage is metered in credits on every plan
- Paid prices are material: Pro $49/person/month ($37 billed annually), Team $99 ($64 annually) on 2026-12-25
- Vendor claims are documented claims, not independent tests.
