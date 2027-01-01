# OpenAI dots — Dependency upgrade check (coding-and-development)

[OpenAI dots overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for OpenAI dots

OpenAI dots is hosted always-on personal agent inside ChatGPT, with its own cloud computer and browser. This coding-and-development guide is written for that shape and ties directly to your document staleness sweep skill work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current document staleness sweep skill setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Read the changelog for breaking changes before upgrading.
2. Check the licence of the new version and any new transitive packages.
3. Upgrade one dependency at a time and run the full test suite.
4. Pin exact versions and record why the upgrade was accepted.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: dots can still make mistakes; OpenAI itself says to review consequential work.

## Evidence of done

- The dependency upgrade check artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Dots can still make mistakes; OpenAI itself says to review consequential work
- Usage allowances for deeper work are not published as exact numbers; Plus has a temporarily raised daily limit that may go down
- Availability is rolling out gradually and varies by plan, age (18+ on Plus/Pro), region, workspace, and residency settings
- Vendor claims are documented claims, not independent tests.
