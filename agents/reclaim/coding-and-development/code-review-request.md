# Reclaim — Code review request (coding-and-development)

[Reclaim overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Reclaim

Reclaim is aI calendar and scheduling assistant layered on Google Calendar or Outlook that auto-schedules focus time, habits, tasks, buffers and smart meetings by priority. This coding-and-development guide is written for that shape and ties directly to your leaving reclaim cleanup work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current leaving reclaim cleanup setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Keep the diff small and single-purpose; split unrelated changes out.
2. Explain why the change exists, not only what it does.
3. Point reviewers to the riskiest lines and the tests that cover them.
4. Never merge generated or unread code; a human reads every line first.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: auto-rescheduling can move flexible events unexpectedly without locking settings; review moves weekly.

## Evidence of done

- The code review request artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Auto-rescheduling can move flexible events unexpectedly without locking settings; review moves weekly
- Only Google and Outlook calendars; no standalone calendar replacement
- Free Lite: 1-week scheduling horizon, 1 Scheduling Link, 1 Habit, limited integrations
- Vendor claims are documented claims, not independent tests.
