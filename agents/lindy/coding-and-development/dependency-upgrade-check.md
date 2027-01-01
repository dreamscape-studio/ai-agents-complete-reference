# Lindy — Dependency upgrade check (coding-and-development)

[Lindy overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Lindy

Lindy is hosted AI teammate / AI employee for individuals and teams, centred on Slack and connected work tools. This coding-and-development guide is written for that shape and ties directly to your draft replies in your voice work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current draft replies in your voice setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Read the changelog for breaking changes before upgrading.
2. Check the licence of the new version and any new transitive packages.
3. Upgrade one dependency at a time and run the full test suite.
4. Pin exact versions and record why the upgrade was accepted.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: per-active-user billing grows quickly because anyone using Lindy in Slack takes a seat.

## Evidence of done

- The dependency upgrade check artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Per-active-user billing grows quickly because anyone using Lindy in Slack takes a seat
- No permanent free plan; free credits/trial last 7 days
- Monthly credits expire; heavy research/builds and premium models drain the pool
- Vendor claims are documented claims, not independent tests.
