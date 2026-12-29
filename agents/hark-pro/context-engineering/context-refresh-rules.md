# Hark Pro — Context refresh rules (context-engineering)

[Hark Pro overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Hark Pro

Hark Pro is closed cloud personal-agent app with a cloud computer-use agent (Handoff). This context-engineering guide is written for that shape and ties directly to your dentist and optician admin work: use the documented surface, not a demo. Checked 2026-12-29; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current dentist and optician admin setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Name what triggers a refresh: time, topic change, correction.
2. Refresh corrections immediately, summaries on a schedule.
3. Version the context so a bad refresh can be rolled back.
4. Test that a corrected fact stays corrected.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: usage limits are described only as multiples, not concrete quotas.

## Evidence of done

- The context refresh rules artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Usage limits are described only as multiples, not concrete quotas
- Work happens in Hark's cloud, not solely on your device
- Credential, payment, email and calendar access is a large trust boundary
- Vendor claims are documented claims, not independent tests.
