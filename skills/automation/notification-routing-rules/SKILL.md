---
name: notification-routing-rules
description: "Use when routing alerts and messages to the right people by type, severity, and time."
license: MIT
---

# Notification Routing Rules

## When to use

Everyone gets every alert and starts ignoring them.

## Inputs

- Alert types and severities
- Team roles and rotas
- Quiet hours
- Escalation paths

## Steps

1. Classify notifications by urgency and required action
2. Route to role owners, not whole teams, by default
3. Respect quiet hours for non-critical items
4. Escalate unacknowledged critical alerts stepwise
5. Review notification volume per person monthly

## Output

Routing rules with escalation and volume review.

## Quality checks

- Critical alerts acknowledged quickly
- Quiet hours respected
- Volume per person sustainable

## Limits

- Escalation must reach humans, not only inboxes
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
