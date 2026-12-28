# Ohai — Queue and backpressure (reliability-engineering)

[Ohai overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Ohai

Ohai is household/family AI assistant; shared-calendar and task-coordination app. This reliability-engineering guide is written for that shape and ties directly to your elder parent checkin coordination work: use the documented surface, not a demo. Checked 2026-12-28; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current elder parent checkin coordination setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Decide what must never fail silently and what may wait until morning.
2. Make retries idempotent so a repeat never double-sends or double-pays.
3. Test backup restore, not just backup creation.
4. Write the incident runbook before the incident, with named owners.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: shared household calendars and family task coordination are Premium features.

## Evidence of done

- The output itself, saved or linked, dated, with numbers you measured
- Open questions listed instead of guessed
- A named owner for the next review date

## Limits

- Shared household calendars and family task coordination are Premium features
- Pricing scales by number of people; no published annual discount found
- Exact free-tier limits and trial length unpublished on fetched pages
- Vendor claims are documented claims, not independent tests.
