---
name: calendar-event-creation-flow
description: "Use when turning requests, forms, or messages into correctly detailed calendar events."
license: MIT
---

# Calendar Event Creation Flow

## When to use

Events are created missing locations, links, or guests.

## Inputs

- Request sources
- Calendar system
- Required fields
- Time zone handling

## Steps

1. Require title, time, duration, location or link, and guests
2. Convert time zones explicitly and show both where relevant
3. Attach agenda or documents at creation
4. Send invitations with response tracking
5. Remind organisers of unanswered invitations

## Output

Event creation flow with required-field checks.

## Quality checks

- No event lacks location or link
- Time zones explicit
- Unanswered invites chased

## Limits

- Guest email addresses are personal data
- Handle accordingly
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
