# Self-Reported Energy Task Ordering

[Rene overview](../../README.md) | [Skills](../README.md)

Order the day's tasks using the user's own reported energy pattern, explicitly not inferred from health data or presented as a health assessment.

Keep the thread self-contained: state the goal, the constraints, and what evidence proves it is done, in the same conversation.

> **Health limit.** This page is general scheduling information only. It is not medical advice, diagnosis, or treatment, and Rene is not a substitute for a qualified health professional. For symptoms, emergencies, or personal health decisions, contact a professional or emergency services directly.

## When to use it

Use this for the following job: Order the day's tasks using the user's own reported energy pattern, explicitly not inferred from health data or presented as a health assessment. Skip it for emergencies and for anything needing professional advice; Rene is a planning and drafting agent, not an emergency or medical service.

## Inputs to give Rene

- **Health:** categories shared, purpose per category, review date.

## Workflow

1. Share the minimum categories for the stated purpose
2. Record purpose and review date per category
3. Use scheduling conclusions, not raw detail, in messages
4. Revoke categories that stop earning their place

## Approval gate

Anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. Read-only summaries and drafts may proceed alone.

## Pitfalls

- Sharing every category because setup offered it, long after the purpose changed.
- Accepting a summary as evidence; check the calendar, thread, or confirmation yourself.

## Evidence of done

A consent register entry with purpose and review date. If Rene cannot produce that, the task is not done, however confident the summary sounds.

## Example request

```text
Self-Reported Energy Task Ordering: Order the day's tasks using the user's own reported energy pattern, explicitly not inferred from health data or presented as a health assessment. Show me the result as a short diff or list, flag anything uncertain, and wait for my approval before sending or scheduling anything.
```

---
Original writing for this unofficial reference under the repository MIT licence. Not affiliated with Rene or its maker; official sources win on conflict. Checked 2026-12-25.
