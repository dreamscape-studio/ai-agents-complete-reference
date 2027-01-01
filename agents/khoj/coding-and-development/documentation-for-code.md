# Khoj — Documentation for code (coding-and-development)

[Khoj overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Khoj

Khoj is self-hosted open-source personal AI second brain over your documents and the web, with custom agents and scheduled automations. This coding-and-development guide is written for that shape and ties directly to your web answers work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current web answers setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Document how to build, run and test before documenting internals.
2. Show one worked example with real input and output.
3. Note configuration, limits and known failure modes explicitly.
4. Update docs in the same change as the code they describe.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: maintenance mode: only bug fixes and targeted high-value features; successor project is Pipali.

## Evidence of done

- The documentation for code artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Maintenance mode: only bug fixes and targeted high-value features; successor project is Pipali
- Khoj Cloud is shut down; self-hosting means you run, secure, back up and upgrade the server
- AGPL-3.0 copyleft: network-facing modified deployments must offer source; unsuitable for closed embedding without advice
- Vendor claims are documented claims, not independent tests.
