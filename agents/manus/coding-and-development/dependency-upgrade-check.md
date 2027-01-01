# Manus — Dependency upgrade check (coding-and-development)

[Manus overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Manus

Manus is hosted general-purpose autonomous task agent with cloud computer/sandbox, desktop app and API. This coding-and-development guide is written for that shape and ties directly to your ebook production work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current ebook production setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Read the changelog for breaking changes before upgrading.
2. Check the licence of the new version and any new transitive packages.
3. Upgrade one dependency at a time and run the full test suite.
4. Pin exact versions and record why the upgrade was accepted.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: credit system with no fixed published per-task price; cost predictability is weak.

## Evidence of done

- The dependency upgrade check artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Credit system with no fixed published per-task price; cost predictability is weak
- Free tier uses a lighter model with low concurrency/automation caps
- 2026 ownership disruption, including a reported data backup/deletion window during the Meta unwind — continuity risk
- Vendor claims are documented claims, not independent tests.
