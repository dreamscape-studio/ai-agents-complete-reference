# Meeting Notes Action Extraction

[Rene overview](../../README.md) | [Skills](../README.md)

Extract owners, deadlines, and follow-ups from meeting notes into reminders, flagging anything ambiguous instead of assigning it silently.

Keep the thread self-contained: state the goal, the constraints, and what evidence proves it is done, in the same conversation.

## When to use it

Use this for the following job: Extract owners, deadlines, and follow-ups from meeting notes into reminders, flagging anything ambiguous instead of assigning it silently. Skip it for emergencies and for anything needing professional advice; Rene is a planning and drafting agent, not an emergency or medical service.

## Inputs to give Rene

- **Follow-Up:** who owes what, when it was promised, tone and stop rule.
- **Reminder:** trigger time, wording that prompts action, escalation and stop.

## Workflow

1. State the outstanding item in one sentence
2. Draft the chase with a specific, easy next step
3. Set the stop rule: reply, refusal, or second chase
4. Hold every draft for approval before sending
5. Tie the reminder to preparation or departure, not the event start
6. Write wording that names the next physical action
7. Cap the chain at two nudges plus a summary
8. Stop the chain the moment the task is done or dropped

## Approval gate

Anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. Read-only summaries and drafts may proceed alone.

## Pitfalls

- Chasing on a schedule after the other side has already replied in another thread.
- Reminder chains that nag identically until they are muted and then missed when it matters.
- Accepting a summary as evidence; check the calendar, thread, or confirmation yourself.

## Evidence of done

The draft, its send window, and the stop rule in writing. If Rene cannot produce that, the task is not done, however confident the summary sounds.

## Example request

```text
Meeting Notes Action Extraction: Extract owners, deadlines, and follow-ups from meeting notes into reminders, flagging anything ambiguous instead of assigning it silently. Show me the result as a short diff or list, flag anything uncertain, and wait for my approval before sending or scheduling anything.
```

---
Original writing for this unofficial reference under the repository MIT licence. Not affiliated with Rene or its maker; official sources win on conflict. Checked 2026-12-25.
