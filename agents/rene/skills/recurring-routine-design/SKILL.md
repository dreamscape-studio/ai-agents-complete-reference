---
name: recurring-routine-design
description: "Recurring Routine Design skill."
---

# Recurring Routine Design

[Rene overview](../../README.md) | [Skills](../README.md)

Turn a repeated intention into a calendar routine with a review date, so routines expire unless they still earn their slot.

Because Rene drafts and suggests before sensitive sends or changes, the approval step below is part of the method, not an afterthought.

## When to use it

Use this for the following job: Turn a repeated intention into a calendar routine with a review date, so routines expire unless they still earn their slot. Skip it for emergencies and for anything needing professional advice; Rene is a planning and drafting agent, not an emergency or medical service.

## Inputs to give Rene

- **Calendar:** date window, timezone, minimum gap and buffers.

## Workflow

1. Read availability with buffers applied, not raw gaps
2. Label every time with its timezone
3. Flag tentative and recurring items separately
4. Offer concrete slots rather than open-ended availability

## Approval gate

Anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. Read-only summaries and drafts may proceed alone.

## Pitfalls

- Quoting free time that vanishes once travel and transition buffers are added.
- Accepting a summary as evidence; check the calendar, thread, or confirmation yourself.

## Evidence of done

Concrete slots with timezone labels and buffer assumptions stated. If Rene cannot produce that, the task is not done, however confident the summary sounds.

## Example request

```text
Recurring Routine Design: Turn a repeated intention into a calendar routine with a review date, so routines expire unless they still earn their slot. Show me the result as a short diff or list, flag anything uncertain, and wait for my approval before sending or scheduling anything.
```

## Worked example

Illustrative scenario (invented details): three background automations competing for the same allowance in a busy week. The job: Turn a repeated intention into a calendar routine with a review date, so routines expire unless they still earn their slot.

- **Input — Date window:** weekdays at 08:30, silent at weekends.
- **Input — Timezone:** Europe/London, with all times restated in that zone.
- **Input — Minimum gap and buffers:** no interruptions 09:00–11:00; 30-minute buffers around external meetings.

Run: Rene works the method in order — read availability with buffers applied, not raw gaps; then label every time with its timezone; then flag tentative and recurring items separately. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): concrete slots with timezone labels and buffer assumptions stated. In this scenario that arrives as a one-line status per automation: last run, next run, consumption against budget, dated and checkable against the source in under a minute.

Boundary in play: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Read availability with buffers applied, not raw gaps" goes wrong in that the extraction step silently misses or misreads a field (a date in an attachment, a negated clause, a second page). **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of recurring routine design.
- **Failure:** Quoting free time that vanishes once travel and transition buffers are added. **Recovery:** name the exception or limit in the brief before the run, and check the evidence against the source afterwards — for recurring routine design, against date window.
- **Failure:** An automation keeps running through holidays, travel or a changed situation because nobody paused it. **Recovery:** set pause dates and a resume checklist when the automation is created, not when it misfires; in recurring routine design specifically, compare the result with the evidence expected (concrete slots with timezone labels and buffer assumptions stated) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: concrete slots with timezone labels and buffer assumptions stated.
- [ ] Inputs actually used were the ones named (date window; timezone; minimum gap and buffers) — nothing extra was pulled in.
- [ ] Check consumption (credits, allowance, messages sent) against the budget you set (for recurring routine design, against date window).
- [ ] Confirm the pause/resume control works by testing it once before you need it (for recurring routine design, against date window).
- [ ] Boundary held: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.
- [ ] Uncertain, skipped or guessed items in recurring routine design are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Automations that send, spend or book carry the same approval gates as interactive work — background does not mean unsupervised — in recurring routine design this protects concrete slots with timezone labels and buffer assumptions stated.
- Trigger scope is the narrowest that catches the real event; broad watches over private accounts need explicit justification.
- Every automation has a named owner, a pause method and a review date; orphaned automations get switched off.
- Skill-specific boundary for recurring routine design: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.

## Capability grounding and NOT VERIFIED

Documented basis: calendar availability checks and adding agreed plans (see [Rene capabilities](../../capabilities.md)), bounded by this rule in [Rene safety and privacy](../../safety-and-privacy.md): approval gates — sending in your name, writing to the calendar and changing plans for other people wait for your explicit yes.

NOT VERIFIED: paid pricing, free limits, credits and entitlements are not clearly published on the official website. Confirm the relevant entitlement, limit or behaviour in your own Rene account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

---
Original writing for this unofficial reference under the repository MIT licence. Not affiliated with Rene or its maker; official sources win on conflict. Checked 2026-12-25.
