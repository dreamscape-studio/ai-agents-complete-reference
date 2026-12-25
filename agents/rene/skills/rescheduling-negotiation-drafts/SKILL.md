---
name: rescheduling-negotiation-drafts
description: "Rescheduling Negotiation Drafts skill."
---

# Rescheduling Negotiation Drafts

[Rene overview](../../README.md) | [Skills](../README.md)

Draft reschedule messages that offer two concrete alternatives drawn from real calendar availability, not open-ended 'sometime next week'.

Because Rene drafts and suggests before sensitive sends or changes, the approval step below is part of the method, not an afterthought.

## When to use it

Use this for the following job: Draft reschedule messages that offer two concrete alternatives drawn from real calendar availability, not open-ended 'sometime next week'. Skip it for emergencies and for anything needing professional advice; Rene is a planning and drafting agent, not an emergency or medical service.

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
Rescheduling Negotiation Drafts: Draft reschedule messages that offer two concrete alternatives drawn from real calendar availability, not open-ended 'sometime next week'. Show me the result as a short diff or list, flag anything uncertain, and wait for my approval before sending or scheduling anything.
```

## Worked example

Illustrative scenario (invented details): a group chat that needs one clear decision from five busy people before Friday. The job: Draft reschedule messages that offer two concrete alternatives drawn from real calendar availability, not open-ended 'sometime next week'.

- **Input — Date window:** weekdays at 08:30, silent at weekends.
- **Input — Timezone:** Europe/London, with all times restated in that zone.
- **Input — Minimum gap and buffers:** no interruptions 09:00–11:00; 30-minute buffers around external meetings.

Run: Rene works the method in order — read availability with buffers applied, not raw gaps; then label every time with its timezone; then flag tentative and recurring items separately. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): concrete slots with timezone labels and buffer assumptions stated. In this scenario that arrives as a numbered set of drafts, each labelled with recipient and intended send time, dated and checkable against the source in under a minute.

Boundary in play: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Read availability with buffers applied, not raw gaps" goes wrong in that the extraction step silently misses or misreads a field (a date in an attachment, a negated clause, a second page). **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of rescheduling negotiation drafts.
- **Failure:** Quoting free time that vanishes once travel and transition buffers are added. **Recovery:** name the exception or limit in the brief before the run, and check the evidence against the source afterwards — for rescheduling negotiation drafts, against date window.
- **Failure:** A draft is sent in your name with a commitment, date or tone you never approved. **Recovery:** keep drafts unsent by default; approval must cover the exact final wording, not an earlier version of it; here that means pausing rescheduling negotiation drafts and confirming date window with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: concrete slots with timezone labels and buffer assumptions stated.
- [ ] Inputs actually used were the ones named (date window; timezone; minimum gap and buffers) — nothing extra was pulled in.
- [ ] Check that no other thread received a copy, forward or summary of this exchange (for rescheduling negotiation drafts, against date window).
- [ ] Read the exact final draft once as the recipient: recipient, commitment, date and tone all as intended (for rescheduling negotiation drafts, against date window).
- [ ] Boundary held: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.
- [ ] Uncertain, skipped or guessed items in rescheduling negotiation drafts are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Nothing is sent in your name without your explicit yes on the exact text; silence or an emoji is not approval — in rescheduling negotiation drafts this protects concrete slots with timezone labels and buffer assumptions stated.
- Private details from other threads, health or money context, and third-party personal data stay out of drafts unless you put them there.
- Chasing stops at the ceiling you set — frequency, tone and final step are decided before the first message, not improvised.
- Skill-specific boundary for rescheduling negotiation drafts: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.

## Capability grounding and NOT VERIFIED

Documented basis: calendar availability checks and adding agreed plans (see [Rene capabilities](../../capabilities.md)), bounded by this rule in [Rene safety and privacy](../../safety-and-privacy.md): approval gates — sending in your name, writing to the calendar and changing plans for other people wait for your explicit yes.

NOT VERIFIED: terms describe Rene as new/experimental; features may change or be removed, and the full current feature set is NOT VERIFIED. Confirm the relevant entitlement, limit or behaviour in your own Rene account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

---
Original writing for this unofficial reference under the repository MIT licence. Not affiliated with Rene or its maker; official sources win on conflict. Checked 2026-12-25.
