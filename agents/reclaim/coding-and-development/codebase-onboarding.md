# Reclaim — Codebase onboarding (coding-and-development)

[Reclaim overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Reclaim

Reclaim is aI calendar and scheduling assistant layered on Google Calendar or Outlook that auto-schedules focus time, habits, tasks, buffers and smart meetings by priority. This coding-and-development guide is written for that shape and ties directly to your habit scheduling work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current habit scheduling setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Map the entry points, build command and test command before changing anything.
2. Read the README, contribution guide and recent commits for local conventions.
3. Trace one real request or feature end to end and note the files it touches.
4. Write down open questions and verify each against code, not assumptions.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: auto-rescheduling can move flexible events unexpectedly without locking settings; review moves weekly.

## Evidence of done

- The codebase onboarding artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Auto-rescheduling can move flexible events unexpectedly without locking settings; review moves weekly
- Only Google and Outlook calendars; no standalone calendar replacement
- Free Lite: 1-week scheduling horizon, 1 Scheduling Link, 1 Habit, limited integrations
- Vendor claims are documented claims, not independent tests.
