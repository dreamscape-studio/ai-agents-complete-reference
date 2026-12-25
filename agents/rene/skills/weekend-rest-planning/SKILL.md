---
name: weekend-rest-planning
description: "Weekend Rest Planning skill."
---

# Weekend Rest Planning

[Rene overview](../../README.md) | [Skills](../README.md)

Plan a weekend that balances social plans, exercise, and unstructured rest, defending at least one unscheduled block.

Keep the thread self-contained: state the goal, the constraints, and what evidence proves it is done, in the same conversation.

> **Health limit.** This page is general scheduling information only. It is not medical advice, diagnosis, or treatment, and Rene is not a substitute for a qualified health professional. For symptoms, emergencies, or personal health decisions, contact a professional or emergency services directly.

## When to use it

Use this for the following job: Plan a weekend that balances social plans, exercise, and unstructured rest, defending at least one unscheduled block. Skip it for emergencies and for anything needing professional advice; Rene is a planning and drafting agent, not an emergency or medical service.

## Inputs to give Rene

- **Calendar:** date window, timezone, minimum gap and buffers.
- **Reminder:** trigger time, wording that prompts action, escalation and stop.

## Workflow

1. Read availability with buffers applied, not raw gaps
2. Label every time with its timezone
3. Flag tentative and recurring items separately
4. Offer concrete slots rather than open-ended availability
5. Tie the reminder to preparation or departure, not the event start
6. Write wording that names the next physical action
7. Cap the chain at two nudges plus a summary
8. Stop the chain the moment the task is done or dropped

## Approval gate

Anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. Read-only summaries and drafts may proceed alone.

## Pitfalls

- Quoting free time that vanishes once travel and transition buffers are added.
- Reminder chains that nag identically until they are muted and then missed when it matters.
- Accepting a summary as evidence; check the calendar, thread, or confirmation yourself.

## Evidence of done

Concrete slots with timezone labels and buffer assumptions stated. If Rene cannot produce that, the task is not done, however confident the summary sounds.

## Example request

```text
Weekend Rest Planning: Plan a weekend that balances social plans, exercise, and unstructured rest, defending at least one unscheduled block. Show me the result as a short diff or list, flag anything uncertain, and wait for my approval before sending or scheduling anything.
```

## Worked example

Illustrative scenario (invented details): fitting three workouts around a calendar that already has two immovable evening events. The job: Plan a weekend that balances social plans, exercise, and unstructured rest, defending at least one unscheduled block.

- **Input — Date window:** every Monday 09:00, plus a manual run on request.
- **Input — Timezone:** Europe/London, with all times restated in that zone.
- **Input — Minimum gap and buffers:** no interruptions 09:00–11:00; 30-minute buffers around external meetings.
- **Input — Trigger time:** the next 14 days only, then review.

Run: Rene works the method in order — read availability with buffers applied, not raw gaps; then label every time with its timezone; then flag tentative and recurring items separately. The remaining steps (5 more) run only after that checkpoint.

Output (evidence of done): concrete slots with timezone labels and buffer assumptions stated. In this scenario that arrives as the agreed evening/day shape with the protected window and moved items listed, dated and checkable against the source in under a minute.

Boundary in play: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Read availability with buffers applied, not raw gaps" goes wrong in that the extraction step silently misses or misreads a field (a date in an attachment, a negated clause, a second page). **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of weekend rest planning.
- **Failure:** Quoting free time that vanishes once travel and transition buffers are added. **Recovery:** name the exception or limit in the brief before the run, and check the evidence against the source afterwards — for weekend rest planning, against date window.
- **Failure:** A plan treats the sleep or recovery window as elastic and quietly borrows from it every busy evening. **Recovery:** decide exceptions in advance and name them; a crossing that was not pre-agreed gets moved, shortened or explicitly accepted; for weekend rest planning, re-check date window against the source before re-running.

## Verification checklist

- [ ] Evidence exists and matches the brief: concrete slots with timezone labels and buffer assumptions stated.
- [ ] Inputs actually used were the ones named (date window; timezone; minimum gap and buffers) — nothing extra was pulled in.
- [ ] Confirm exactly which health categories are shared, in the source app's own settings (for weekend rest planning, against date window).
- [ ] Check the final plan protects the agreed sleep/rest window on paper, evening by evening (for weekend rest planning, against date window).
- [ ] Boundary held: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.
- [ ] Uncertain, skipped or guessed items in weekend rest planning are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- This is scheduling and planning support only — not medical advice, diagnosis or treatment; emergencies go to emergency services directly — in weekend rest planning this protects concrete slots with timezone labels and buffer assumptions stated.
- Health categories are shared one at a time with explicit consent, and minimised before anything is shared with other people.
- Health details never appear in messages to employers, family or groups unless you wrote them there yourself.
- Skill-specific boundary for weekend rest planning: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.

## Capability grounding and NOT VERIFIED

This skill relies on chat and voice requests, summaries/artifacts, and task scheduling/management by text (Messages, WhatsApp or Telegram), as documented in [Rene capabilities](../../capabilities.md). The governing rule from [Rene safety and privacy](../../safety-and-privacy.md) is: approval gates — sending in your name, writing to the calendar and changing plans for other people wait for your explicit yes.

NOT VERIFIED: outputs can be incomplete or inaccurate and are not a substitute for medical, legal, financial, safety or emergency advice. Confirm the relevant entitlement, limit or behaviour in your own Rene account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

---
Original writing for this unofficial reference under the repository MIT licence. Not affiliated with Rene or its maker; official sources win on conflict. Checked 2026-12-25.
