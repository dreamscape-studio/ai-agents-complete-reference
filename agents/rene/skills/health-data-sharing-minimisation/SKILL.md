# Health Data Sharing Minimisation

[Rene overview](../../README.md) | [Skills](../README.md)

Share the least health information possible in any plan or message: scheduling conclusions without underlying sleep or heart-rate detail.

This uses Rene's documented surface: connected calendar, chosen Apple Health categories, and email, notes, reminders, travel changes, and follow-ups per its FAQ.

> **Health limit.** This page is general scheduling information only. It is not medical advice, diagnosis, or treatment, and Rene is not a substitute for a qualified health professional. For symptoms, emergencies, or personal health decisions, contact a professional or emergency services directly.

## When to use it

Use this for the following job: Share the least health information possible in any plan or message: scheduling conclusions without underlying sleep or heart-rate detail. Skip it for emergencies and for anything needing professional advice; Rene is a planning and drafting agent, not an emergency or medical service.

## Inputs to give Rene

- **Sleep:** target wake time, latest acceptable wind-down start, which evenings are exceptions.
- **Health:** categories shared, purpose per category, review date.

## Workflow

1. Work backwards from the wake time to a wind-down start
2. List evening items that cross that line
3. Move, shorten, or explicitly accept each crossing
4. Confirm the final evening shape before reminders are set
5. Share the minimum categories for the stated purpose
6. Record purpose and review date per category
7. Use scheduling conclusions, not raw detail, in messages
8. Revoke categories that stop earning their place

## Approval gate

Anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. Read-only summaries and drafts may proceed alone.

## Pitfalls

- Treating the sleep window as elastic whenever the evening gets busy; decide exceptions in advance, not at 23:30.
- Sharing every category because setup offered it, long after the purpose changed.
- Accepting a summary as evidence; check the calendar, thread, or confirmation yourself.

## Evidence of done

The agreed wind-down start and the list of items moved to protect it. If Rene cannot produce that, the task is not done, however confident the summary sounds.

## Example request

```text
Health Data Sharing Minimisation: Share the least health information possible in any plan or message: scheduling conclusions without underlying sleep or heart-rate detail. Show me the result as a short diff or list, flag anything uncertain, and wait for my approval before sending or scheduling anything.
```

---
Original writing for this unofficial reference under the repository MIT licence. Not affiliated with Rene or its maker; official sources win on conflict. Checked 2026-12-25.
