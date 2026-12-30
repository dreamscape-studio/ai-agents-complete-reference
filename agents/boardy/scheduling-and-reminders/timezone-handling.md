# Boardy — Timezone handling (scheduling-and-reminders)

[Boardy overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Boardy

Boardy is closed AI introduction service reached by message, email, and optional call; no public product API found (NOT VERIFIED as a formal statement — no official API/SDK page was found on 2026-12-25). This scheduling-and-reminders guide is written for that shape and ties directly to your ask triage work: use the documented surface, not a demo. Checked 2026-12-30; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current ask triage setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Store times with an explicit timezone, never bare local time.
2. Test across a daylight-saving change before trusting a series.
3. Show both zones when participants span regions.
4. Log the zone used for every firing.
5. Apply this with Boardy to your ask triage work first, on a low-stakes example, and keep the evidence before widening scope.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: unconfirmed claims are marked NOT VERIFIED.

## Evidence of done

- The timezone handling artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- unconfirmed claims are marked NOT VERIFIED
- Vendor claims are documented claims, not independent tests.
