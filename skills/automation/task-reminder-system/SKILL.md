---
name: task-reminder-system
description: "Use when building reminders that surface the right task at the right time."
license: MIT
---

# Task Reminder System

## When to use

Tasks are captured but forgotten until overdue.

## Inputs

- Task manager in use
- Task types and urgency
- Notification preferences
- Review cadence

## Steps

1. Set due dates only where real deadlines exist
2. Use start dates or reminders for preparation work
3. Create views: today, this week, waiting on others
4. Escalate overdue critical tasks visibly
5. Review the system weekly and prune stale tasks

## Output

A task system with views, reminders, and weekly review.

## Quality checks

- Today view is short and realistic
- Overdue items are visible, not buried
- Weekly review actually happens

## Limits

- Reminders cannot fix overcommitment
- Prune scope honestly
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
