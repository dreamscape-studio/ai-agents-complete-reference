---
name: preference-profile-maintenance
description: "Preference Profile Maintenance skill."
---

# Preference Profile Maintenance

[Rene overview](../../README.md) | [Skills](../README.md)

Maintain the preference profile Rene plans from (wake time, meeting limits, exercise windows) and prune stale preferences quarterly.

Because Rene drafts and suggests before sensitive sends or changes, the approval step below is part of the method, not an afterthought.

## When to use it

Use this for the following job: Maintain the preference profile Rene plans from (wake time, meeting limits, exercise windows) and prune stale preferences quarterly. Skip it for emergencies and for anything needing professional advice; Rene is a planning and drafting agent, not an emergency or medical service.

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
Preference Profile Maintenance: Maintain the preference profile Rene plans from (wake time, meeting limits, exercise windows) and prune stale preferences quarterly. Show me the result as a short diff or list, flag anything uncertain, and wait for my approval before sending or scheduling anything.
```

## Worked example

Illustrative scenario (invented details): correcting a wrong 'fact' the agent has been confidently reusing for weeks. The job: Maintain the preference profile Rene plans from (wake time, meeting limits, exercise windows) and prune stale preferences quarterly.

- **Input — Date window:** weekdays at 08:30, silent at weekends.
- **Input — Timezone:** Europe/London, with all times restated in that zone.
- **Input — Minimum gap and buffers:** no interruptions 09:00–11:00; 30-minute buffers around external meetings.
- **Input — Trigger time:** weekdays at 08:30, silent at weekends (for trigger time specifically, re-checked at run time).

Run: Rene works the method in order — read availability with buffers applied, not raw gaps; then label every time with its timezone; then flag tentative and recurring items separately. The remaining steps (5 more) run only after that checkpoint.

Output (evidence of done): concrete slots with timezone labels and buffer assumptions stated. In this scenario that arrives as a statement of what is now believed/stored, with the correction replacing the old fact, dated and checkable against the source in under a minute.

Boundary in play: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Read availability with buffers applied, not raw gaps" goes wrong in that the extraction step silently misses or misreads a field (a date in an attachment, a negated clause, a second page). **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of preference profile maintenance.
- **Failure:** Quoting free time that vanishes once travel and transition buffers are added. **Recovery:** name the exception or limit in the brief before the run, and check the evidence against the source afterwards — for preference profile maintenance, against date window.
- **Failure:** Memory is assumed complete, so the agent fills gaps with plausible invention. **Recovery:** require the agent to flag what it does not know instead of completing the pattern; here that means pausing preference profile maintenance and confirming date window with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: concrete slots with timezone labels and buffer assumptions stated.
- [ ] Inputs actually used were the ones named (date window; timezone; minimum gap and buffers) — nothing extra was pulled in.
- [ ] Check that an excluded topic really is absent by asking about it directly (for preference profile maintenance, against date window).
- [ ] Confirm an export exists, is recent, and opens correctly (for preference profile maintenance, against date window).
- [ ] Boundary held: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.
- [ ] Uncertain, skipped or guessed items in preference profile maintenance are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Notes about other people stay minimal and factual; they are your working memory, not a dossier to share — in preference profile maintenance this protects concrete slots with timezone labels and buffer assumptions stated.
- Decide in advance which topics are never stored — health, money, family, credentials — and enforce the exclusion list.
- Corrections replace, not accumulate: an old wrong fact left beside the new one will resurface.
- Skill-specific boundary for preference profile maintenance: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.

## Capability grounding and NOT VERIFIED

This skill relies on calendar availability checks and adding agreed plans, as documented in [Rene capabilities](../../capabilities.md). The governing rule from [Rene safety and privacy](../../safety-and-privacy.md) is: approval gates — sending in your name, writing to the calendar and changing plans for other people wait for your explicit yes.

NOT VERIFIED: features vary by platform, plan, region, device permissions and connected accounts — confirm in your own account. Confirm the relevant entitlement, limit or behaviour in your own Rene account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

---
Original writing for this unofficial reference under the repository MIT licence. Not affiliated with Rene or its maker; official sources win on conflict. Checked 2026-12-25.
