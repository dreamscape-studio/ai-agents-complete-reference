---
name: approval-escalation-flow
description: "Use when escalating stalled approvals through management levels automatically."
license: MIT
---

# Approval Escalation Flow

## When to use

Requests wait on absent approvers indefinitely.

## Inputs

- Approval types
- Delegate rules
- Time limits per level
- Notification channels

## Steps

1. Set time limits per approval level by urgency
2. Allow delegates for planned absences in advance
3. Escalate with full context, not just a reminder
4. Record escalations in the audit trail
5. Report bottleneck approvers monthly

## Output

Escalation flow with delegates and bottleneck reports.

## Quality checks

- No request stalls beyond its limit silently
- Delegates cover absences
- Bottlenecks visible in reports

## Limits

- Escalation should not bypass required separation of duties
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
