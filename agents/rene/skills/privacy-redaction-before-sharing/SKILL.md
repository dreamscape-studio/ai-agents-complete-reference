# Privacy Redaction Before Sharing

[Rene overview](../../README.md) | [Skills](../README.md)

Strip health details, addresses, and account references from a plan or summary before it is shared with anyone else.

Keep the thread self-contained: state the goal, the constraints, and what evidence proves it is done, in the same conversation.

> **Health limit.** This page is general scheduling information only. It is not medical advice, diagnosis, or treatment, and Rene is not a substitute for a qualified health professional. For symptoms, emergencies, or personal health decisions, contact a professional or emergency services directly.

## When to use it

Use this for the following job: Strip health details, addresses, and account references from a plan or summary before it is shared with anyone else. Skip it for emergencies and for anything needing professional advice; Rene is a planning and drafting agent, not an emergency or medical service.

## Inputs to give Rene

- **Privacy:** what must never be shared, who receives the output, redaction rules.
- **Health:** categories shared, purpose per category, review date.

## Workflow

1. Identify health, address, and account detail in the material
2. Replace detail with scheduling conclusions
3. Check names, links, and attachments for leakage
4. Share only after a final read of the exact text
5. Share the minimum categories for the stated purpose
6. Record purpose and review date per category
7. Use scheduling conclusions, not raw detail, in messages
8. Revoke categories that stop earning their place

## Approval gate

Anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. Read-only summaries and drafts may proceed alone.

## Pitfalls

- Redacting the body but leaving the revealing detail in a subject line, filename, or calendar title.
- Sharing every category because setup offered it, long after the purpose changed.
- Accepting a summary as evidence; check the calendar, thread, or confirmation yourself.

## Evidence of done

The redacted text plus a note of what was removed and why. If Rene cannot produce that, the task is not done, however confident the summary sounds.

## Example request

```text
Privacy Redaction Before Sharing: Strip health details, addresses, and account references from a plan or summary before it is shared with anyone else. Show me the result as a short diff or list, flag anything uncertain, and wait for my approval before sending or scheduling anything.
```

---
Original writing for this unofficial reference under the repository MIT licence. Not affiliated with Rene or its maker; official sources win on conflict. Checked 2026-12-25.
