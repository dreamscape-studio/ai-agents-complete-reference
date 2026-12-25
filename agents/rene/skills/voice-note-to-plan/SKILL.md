---
name: voice-note-to-plan
description: "Voice Note To Plan skill."
---

# Voice Note to Plan

[Rene overview](../../README.md) | [Skills](../README.md)

Turn a spoken brain-dump into a structured plan with dates, owners, and open questions, read back by text for correction before anything is scheduled.

Because Rene drafts and suggests before sensitive sends or changes, the approval step below is part of the method, not an afterthought.

## When to use it

Use this for the following job: Turn a spoken brain-dump into a structured plan with dates, owners, and open questions, read back by text for correction before anything is scheduled. Skip it for emergencies and for anything needing professional advice; Rene is a planning and drafting agent, not an emergency or medical service.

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
Voice Note to Plan: Turn a spoken brain-dump into a structured plan with dates, owners, and open questions, read back by text for correction before anything is scheduled. Show me the result as a short diff or list, flag anything uncertain, and wait for my approval before sending or scheduling anything.
```

## Worked example

Illustrative scenario (invented details): a Sunday-evening review turning a messy week into three priorities and a realistic Monday. The job: Turn a spoken brain-dump into a structured plan with dates, owners, and open questions, read back by text for correction before anything is scheduled.

- **Input — Date window:** every Monday 09:00, plus a manual run on request.
- **Input — Timezone:** Europe/London, with all times restated in that zone.
- **Input — Minimum gap and buffers:** no interruptions 09:00–11:00; 30-minute buffers around external meetings.
- **Input — Trigger time:** the next 14 days only, then review.

Run: Rene works the method in order — read availability with buffers applied, not raw gaps; then label every time with its timezone; then flag tentative and recurring items separately. The remaining steps (5 more) run only after that checkpoint.

Output (evidence of done): concrete slots with timezone labels and buffer assumptions stated. In this scenario that arrives as three priorities, an explicit cut list, and unconfirmed items marked as such, dated and checkable against the source in under a minute.

Boundary in play: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Read availability with buffers applied, not raw gaps" goes wrong in that the extraction step silently misses or misreads a field (a date in an attachment, a negated clause, a second page). **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of voice note to plan.
- **Failure:** Quoting free time that vanishes once travel and transition buffers are added. **Recovery:** name the exception or limit in the brief before the run, and check the evidence against the source afterwards — for voice note to plan, against date window.
- **Failure:** The plan is built on best-case timings and collapses at the first delay. **Recovery:** plan from worst realistic timings, keep one buffer block unbooked, and decide in advance what drops first; here that means pausing voice note to plan and confirming date window with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: concrete slots with timezone labels and buffer assumptions stated.
- [ ] Inputs actually used were the ones named (date window; timezone; minimum gap and buffers) — nothing extra was pulled in.
- [ ] Confirm the cut list is explicit and the remaining load fits the hours available (for voice note to plan, against date window).
- [ ] Verify unconfirmed items are marked as such, not presented as settled (for voice note to plan, against date window).
- [ ] Boundary held: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.
- [ ] Uncertain, skipped or guessed items in voice note to plan are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Personal context used for planning stays private; shared versions contain only what others need — in voice note to plan this protects concrete slots with timezone labels and buffer assumptions stated.
- Plans affecting other people, money or bookings are proposals until approved/confirmed by those involved.
- Rest and recovery are planned commitments, not the residue after everything else.
- Skill-specific boundary for voice note to plan: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.

## Capability grounding and NOT VERIFIED

Grounding: [Rene capabilities](../../capabilities.md) documents chat and voice requests, summaries/artifacts, and task scheduling/management by text (Messages, WhatsApp or Telegram); [Rene safety and privacy](../../safety-and-privacy.md) sets this boundary: approval gates — sending in your name, writing to the calendar and changing plans for other people wait for your explicit yes. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: terms describe Rene as new/experimental; features may change or be removed, and the full current feature set is NOT VERIFIED. Confirm the relevant entitlement, limit or behaviour in your own Rene account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

---
Original writing for this unofficial reference under the repository MIT licence. Not affiliated with Rene or its maker; official sources win on conflict. Checked 2026-12-25.
