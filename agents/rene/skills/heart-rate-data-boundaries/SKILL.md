---
name: heart-rate-data-boundaries
description: "Heart Rate Data Boundaries skill."
---

# Heart-Rate Data Boundaries

[Rene overview](../../README.md) | [Skills](../README.md)

Decide whether heart-rate category sharing is needed at all for a planning goal, and record what Rene may and may not do with that category.

Keep the thread self-contained: state the goal, the constraints, and what evidence proves it is done, in the same conversation.

> **Health limit.** This page is general scheduling information only. It is not medical advice, diagnosis, or treatment, and Rene is not a substitute for a qualified health professional. For symptoms, emergencies, or personal health decisions, contact a professional or emergency services directly.

## When to use it

Use this for the following job: Decide whether heart-rate category sharing is needed at all for a planning goal, and record what Rene may and may not do with that category. Skip it for emergencies and for anything needing professional advice; Rene is a planning and drafting agent, not an emergency or medical service.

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
Heart-Rate Data Boundaries: Decide whether heart-rate category sharing is needed at all for a planning goal, and record what Rene may and may not do with that category. Show me the result as a short diff or list, flag anything uncertain, and wait for my approval before sending or scheduling anything.
```

## Worked example

Illustrative scenario (invented details): fitting three workouts around a calendar that already has two immovable evening events. The job: Decide whether heart-rate category sharing is needed at all for a planning goal, and record what Rene may and may not do with that category.

- **Input — Date window:** every Monday 09:00, plus a manual run on request.
- **Input — Timezone:** Europe/London, with all times restated in that zone.
- **Input — Minimum gap and buffers:** no interruptions 09:00–11:00; 30-minute buffers around external meetings.
- **Input — Trigger time:** weekdays at 08:30, silent at weekends.

Run: Rene works the method in order — read availability with buffers applied, not raw gaps; then label every time with its timezone; then flag tentative and recurring items separately. The remaining steps (5 more) run only after that checkpoint.

Output (evidence of done): concrete slots with timezone labels and buffer assumptions stated. In this scenario that arrives as the agreed evening/day shape with the protected window and moved items listed, dated and checkable against the source in under a minute.

Boundary in play: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Read availability with buffers applied, not raw gaps" goes wrong in that the extraction step silently misses or misreads a field (a date in an attachment, a negated clause, a second page). **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of heart-rate data boundaries.
- **Failure:** Quoting free time that vanishes once travel and transition buffers are added. **Recovery:** name the exception or limit in the brief before the run, and check the evidence against the source afterwards — for heart-rate data boundaries, against date window.
- **Failure:** Health data is read more broadly than the category the user chose to share. **Recovery:** share one category at a time, confirm what the agent can see, and revoke categories that stop being useful; in heart-rate data boundaries specifically, compare the result with the evidence expected (concrete slots with timezone labels and buffer assumptions stated) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: concrete slots with timezone labels and buffer assumptions stated.
- [ ] Inputs actually used were the ones named (date window; timezone; minimum gap and buffers) — nothing extra was pulled in.
- [ ] Confirm exactly which health categories are shared, in the source app's own settings (for heart-rate data boundaries, against date window).
- [ ] Check the final plan protects the agreed sleep/rest window on paper, evening by evening (for heart-rate data boundaries, against date window).
- [ ] Boundary held: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.
- [ ] Uncertain, skipped or guessed items in heart-rate data boundaries are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Health details never appear in messages to employers, family or groups unless you wrote them there yourself — in heart-rate data boundaries this protects concrete slots with timezone labels and buffer assumptions stated.
- This is scheduling and planning support only — not medical advice, diagnosis or treatment; emergencies go to emergency services directly.
- Health categories are shared one at a time with explicit consent, and minimised before anything is shared with other people.
- Skill-specific boundary for heart-rate data boundaries: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.

## Capability grounding and NOT VERIFIED

Grounding: [Rene capabilities](../../capabilities.md) documents Apple Health categories you choose to share (sleep, steps, workouts, heart rate); [Rene safety and privacy](../../safety-and-privacy.md) sets this boundary: least privilege applied to health data — one Apple Health category at a time, minimised before anything is shared. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: outputs can be incomplete or inaccurate and are not a substitute for medical, legal, financial, safety or emergency advice. Confirm the relevant entitlement, limit or behaviour in your own Rene account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

---
Original writing for this unofficial reference under the repository MIT licence. Not affiliated with Rene or its maker; official sources win on conflict. Checked 2026-12-25.
