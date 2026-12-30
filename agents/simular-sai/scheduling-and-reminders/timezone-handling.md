# Simular Sai — Timezone handling (scheduling-and-reminders)

[Simular Sai overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Simular Sai

Simular Sai is hosted computer-use agent / autonomous computer, plus Sai API for developers. This scheduling-and-reminders guide is written for that shape and ties directly to your event registration processing work: use the documented surface, not a demo. Checked 2026-12-30; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current event registration processing setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Store times with an explicit timezone, never bare local time.
2. Test across a daylight-saving change before trusting a series.
3. Show both zones when participants span regions.
4. Log the zone used for every firing.
5. Apply this with Simular Sai to your event registration processing work first, on a low-stakes example, and keep the evidence before widening scope.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: unconfirmed claims are marked NOT VERIFIED.

## Evidence of done

- The timezone handling artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- unconfirmed claims are marked NOT VERIFIED
- Vendor claims are documented claims, not independent tests.
