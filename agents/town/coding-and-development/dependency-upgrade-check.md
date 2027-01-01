# Town — Dependency upgrade check (coding-and-development)

[Town overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Town

Town is hosted work-focused personal assistant/agent, one per user, with team plans. This coding-and-development guide is written for that shape and ties directly to your label archive rules work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current label archive rules setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Read the changelog for breaking changes before upgrading.
2. Check the licence of the new version and any new transitive packages.
3. Upgrade one dependency at a time and run the full test suite.
4. Pin exact versions and record why the upgrade was accepted.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: credit metering makes real monthly cost hard to predict; per-task credit cost is not published in sources checked.

## Evidence of done

- The dependency upgrade check artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Credit metering makes real monthly cost hard to predict; per-task credit cost is not published in sources checked
- Free tier is tightly capped; custom routines/triggers and assistant collaboration are paywalled
- Sign-in documented mainly via Google/Microsoft accounts
- Vendor claims are documented claims, not independent tests.
