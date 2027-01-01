# Hark Pro — Bug reproduction brief (coding-and-development)

[Hark Pro overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Hark Pro

Hark Pro is closed cloud personal-agent app with a cloud computer-use agent (Handoff). This coding-and-development guide is written for that shape and ties directly to your council tax band check work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current council tax band check setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. State expected versus actual behaviour in one sentence each.
2. Record exact steps, input, environment and version that reproduce the bug.
3. Shrink the case to the smallest example that still fails.
4. Attach logs and error text verbatim; redact secrets before sharing.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: usage limits are described only as multiples, not concrete quotas.

## Evidence of done

- The bug reproduction brief artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Usage limits are described only as multiples, not concrete quotas
- Work happens in Hark's cloud, not solely on your device
- Credential, payment, email and calendar access is a large trust boundary
- Vendor claims are documented claims, not independent tests.
