# Orbits — Queue and backpressure (reliability-engineering)

[Orbits overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Orbits

Orbits is managed household app plus text/group-chat agent; shared Home and private You spaces. This reliability-engineering guide is written for that shape and ties directly to your home vs you visibility triage work: use the documented surface, not a demo. Checked 2026-12-28; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current home vs you visibility triage setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Decide what must never fail silently and what may wait until morning.
2. Make retries idempotent so a repeat never double-sends or double-pays.
3. Test backup restore, not just backup creation.
4. Write the incident runbook before the incident, with named owners.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: users must be at least 18 (or legal age in their jurisdiction) under the terms..

## Evidence of done

- The output itself, saved or linked, dated, with numbers you measured
- Open questions listed instead of guessed
- A named owner for the next review date

## Limits

- Users must be at least 18 (or legal age in their jurisdiction) under the terms.
- Text features process registered phone numbers only.
- No public agent API.
- Vendor claims are documented claims, not independent tests.
