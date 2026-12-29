---
name: recurring-report-delivery
description: "Use when delivering scheduled reports to stakeholders with consistent format and timing."
license: MIT
---

# Recurring Report Delivery

## When to use

Stakeholders chase updates that arrive late or inconsistent.

## Inputs

- Report content and sources
- Audience
- Schedule
- Delivery channel

## Steps

1. Freeze a template: headline metrics, changes, risks, next steps
2. Automate data pulls and chart updates
3. Add commentary on what changed and why
4. Deliver at a fixed time with archive copies
5. Track opens or acknowledgements for critical reports

## Output

Scheduled reports with commentary and archives.

## Quality checks

- Reports arrive on schedule
- Commentary explains changes
- Archive allows trend comparison

## Limits

- Automated numbers need a human sanity check before sending
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
