---
name: meeting-notes-automation
description: "Use when turning meeting recordings or notes into summaries and action items automatically."
license: MIT
---

# Meeting Notes Automation

## When to use

Decisions and tasks from meetings get lost.

## Inputs

- Meeting platform and recording consent
- Note template
- Task system
- Distribution list

## Steps

1. Get consent before recording or transcribing
2. Use a fixed template: decisions, actions, owners, deadlines
3. Extract action items into the task system with owners
4. Send the summary to attendees within a day
5. Archive notes linked to the calendar event

## Output

Automated meeting summaries with tracked action items.

## Quality checks

- Every action has an owner and date
- Summary sent within a day
- Recording consent obtained

## Limits

- Recording laws vary by region
- Inform all participants
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
