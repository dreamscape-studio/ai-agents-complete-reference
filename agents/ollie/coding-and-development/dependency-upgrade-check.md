# Ollie — Dependency upgrade check (coding-and-development)

[Ollie overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Ollie

Ollie is hosted text-message family/personal assistant — SHUT DOWN effective 2026-11-06. This coding-and-development guide is written for that shape and ties directly to your export completeness audit work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current export completeness audit setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Read the changelog for breaking changes before upgrading.
2. Check the licence of the new version and any new transitive packages.
3. Upgrade one dependency at a time and run the full test suite.
4. Pin exact versions and record why the upgrade was accepted.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: service is closed; it cannot be adopted as a current product.

## Evidence of done

- The dependency upgrade check artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Service is closed; it cannot be adopted as a current product
- The shutdown is a continuity-risk lesson for hosted agents holding family memory
- (Historical) Message metering could make chatty family use expensive
- Vendor claims are documented claims, not independent tests.
