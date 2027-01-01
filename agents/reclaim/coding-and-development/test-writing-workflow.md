# Reclaim — Test writing workflow (coding-and-development)

[Reclaim overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Reclaim

Reclaim is aI calendar and scheduling assistant layered on Google Calendar or Outlook that auto-schedules focus time, habits, tasks, buffers and smart meetings by priority. This coding-and-development guide is written for that shape and ties directly to your link sharing rules work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current link sharing rules setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Write the failing test that proves the bug or missing behaviour first.
2. Cover the happy path, one boundary case and one failure case.
3. Run the full relevant suite, not only the new test.
4. Delete or fix flaky tests; a suite nobody trusts protects nothing.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: auto-rescheduling can move flexible events unexpectedly without locking settings; review moves weekly.

## Evidence of done

- The test writing workflow artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Auto-rescheduling can move flexible events unexpectedly without locking settings; review moves weekly
- Only Google and Outlook calendars; no standalone calendar replacement
- Free Lite: 1-week scheduling horizon, 1 Scheduling Link, 1 Habit, limited integrations
- Vendor claims are documented claims, not independent tests.
