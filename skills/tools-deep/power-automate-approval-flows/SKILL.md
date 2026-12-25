---
name: power-automate-approval-flows
description: "Use when: approval flows with reminders and escalation in Power Automate."
license: MIT
---

# Power Automate Approval Flows

Category: automation

## When to use

Reach for this skill when the work calls for approval flows with reminders and escalation in Power Automate. It gives a concrete, checkable path rather than general advice, and it ends with evidence that the result works.

## Inputs

- Trigger, inputs, outputs, and owner
- Test data that cannot harm live records
- Failure alert path and kill-switch plan

## Steps

1. Map trigger, inputs, outputs, owner, and failure alerts on paper before building.
2. Build the smallest end-to-end version of approval flows with reminders and escalation in Power Automate using test data only.
3. Add guards: deduplication or idempotency keys, filters, and approval for irreversible actions.
4. Verify approvals complete with a full audit trail, including one deliberate failure run.
5. Add run-history logging, a kill switch, and a note of whose credentials it uses.
6. Roll out to live data in stages and review the first runs manually.

## Outputs

- Working automation with test evidence
- Run log and failure alert
- Owner/credentials/kill-switch note

## Limits

- API rate limits and plan quotas cap throughput; design for retries with backoff.
- Verify tool versions and platform rules against current documentation before relying on version-specific details.
