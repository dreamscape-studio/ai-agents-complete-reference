# Hark Pro — Queue and backpressure (reliability-engineering)

[Hark Pro overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Hark Pro

Hark Pro is closed cloud personal-agent app with a cloud computer-use agent (Handoff). This reliability-engineering guide is written for that shape and ties directly to your duplicate charge investigation work: use the documented surface, not a demo. Checked 2026-12-28; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current duplicate charge investigation setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Decide what must never fail silently and what may wait until morning.
2. Make retries idempotent so a repeat never double-sends or double-pays.
3. Test backup restore, not just backup creation.
4. Write the incident runbook before the incident, with named owners.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: usage limits are described only as multiples, not concrete quotas.

## Evidence of done

- The output itself, saved or linked, dated, with numbers you measured
- Open questions listed instead of guessed
- A named owner for the next review date

## Limits

- Usage limits are described only as multiples, not concrete quotas
- Work happens in Hark's cloud, not solely on your device
- Credential, payment, email and calendar access is a large trust boundary
- Vendor claims are documented claims, not independent tests.
