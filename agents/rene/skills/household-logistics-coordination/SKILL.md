# Household Logistics Coordination

[Rene overview](../../README.md) | [Skills](../README.md)

Coordinate shared household logistics (shopping windows, chores, pickups) through drafts and reminders the user approves before anyone is messaged.

Rene is reached by text — Messages, WhatsApp, or Telegram — so this works best as a short, explicit exchange rather than a long document.

## When to use it

Use this for the following job: Coordinate shared household logistics (shopping windows, chores, pickups) through drafts and reminders the user approves before anyone is messaged. Skip it for emergencies and for anything needing professional advice; Rene is a planning and drafting agent, not an emergency or medical service.

## Inputs to give Rene

- **Reminder:** trigger time, wording that prompts action, escalation and stop.
- **Household:** shared tasks, who owns each, shopping or pickup windows.

## Workflow

1. Tie the reminder to preparation or departure, not the event start
2. Write wording that names the next physical action
3. Cap the chain at two nudges plus a summary
4. Stop the chain the moment the task is done or dropped
5. List shared logistics with owners, not just tasks
6. Batch errands around fixed anchors
7. Draft the coordination message for approval
8. Close the loop when each item is confirmed done

## Approval gate

Anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. Read-only summaries and drafts may proceed alone.

## Pitfalls

- Reminder chains that nag identically until they are muted and then missed when it matters.
- Coordinating tasks without owners, so everyone assumes someone else has it.
- Accepting a summary as evidence; check the calendar, thread, or confirmation yourself.

## Evidence of done

The chain timings, wording, and stop condition. If Rene cannot produce that, the task is not done, however confident the summary sounds.

## Example request

```text
Household Logistics Coordination: Coordinate shared household logistics (shopping windows, chores, pickups) through drafts and reminders the user approves before anyone is messaged. Show me the result as a short diff or list, flag anything uncertain, and wait for my approval before sending or scheduling anything.
```

---
Original writing for this unofficial reference under the repository MIT licence. Not affiliated with Rene or its maker; official sources win on conflict. Checked 2026-12-25.
