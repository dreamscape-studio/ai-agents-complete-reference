---
name: document-approval-workflow
description: "Use when routing documents for review and approval with audit trails."
license: MIT
---

# Document Approval Workflow

## When to use

Approvals stall in email threads without records.

## Inputs

- Document types
- Approver roles
- Escalation timing
- Signature needs

## Steps

1. Define approval chains by document type and value
2. Notify approvers with deadline and context summary
3. Allow approve, reject with reason, or request changes
4. Escalate automatically when deadlines pass
5. Keep an immutable record of who approved what and when

## Output

Approval routing with escalation and audit trail.

## Quality checks

- Every approval attributable to a person and time
- Stalled items escalate automatically
- Rejections carry reasons

## Limits

- Electronic signature validity varies by jurisdiction and document type
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
