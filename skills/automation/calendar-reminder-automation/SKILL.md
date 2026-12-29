---
name: calendar-reminder-automation
description: "Use when building reminder flows so events, deadlines, and preparations are never missed."
license: MIT
---

# Calendar Reminder Automation

## When to use

Appointments or deadlines are forgotten despite a calendar.

## Inputs

- Calendar system
- Event types
- Preparation time needed
- Notification channels

## Steps

1. Set default reminders by event type, not one global value
2. Add preparation reminders for travel, documents, or materials
3. Escalate critical deadlines with repeated nudges
4. Sync reminders across phone and desktop
5. Audit weekly for events lacking reminders

## Output

Reminder rules per event type with escalation for critical items.

## Quality checks

- Every event type has fitting lead time
- Critical items escalate
- No reminder storms for trivial events

## Limits

- Reminders support memory
- They do not replace confirming appointments
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
