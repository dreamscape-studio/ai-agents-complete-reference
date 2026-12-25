---
name: weekly-life-review
description: "Weekly Life Review skill."
---

# Weekly Life Review

[Rene overview](../../README.md) | [Skills](../README.md)

Run a ten-minute weekly review by text: plans kept, sleep and activity patterns in general terms, open follow-ups, and one change for next week.

Rene is reached by text — Messages, WhatsApp, or Telegram — so this works best as a short, explicit exchange rather than a long document.

> **Health limit.** This page is general scheduling information only. It is not medical advice, diagnosis, or treatment, and Rene is not a substitute for a qualified health professional. For symptoms, emergencies, or personal health decisions, contact a professional or emergency services directly.

## When to use it

Use this for the following job: Run a ten-minute weekly review by text: plans kept, sleep and activity patterns in general terms, open follow-ups, and one change for next week. Skip it for emergencies and for anything needing professional advice; Rene is a planning and drafting agent, not an emergency or medical service.

## Inputs to give Rene

- **Sleep:** target wake time, latest acceptable wind-down start, which evenings are exceptions.
- **Follow-Up:** who owes what, when it was promised, tone and stop rule.

## Workflow

1. Work backwards from the wake time to a wind-down start
2. List evening items that cross that line
3. Move, shorten, or explicitly accept each crossing
4. Confirm the final evening shape before reminders are set
5. State the outstanding item in one sentence
6. Draft the chase with a specific, easy next step
7. Set the stop rule: reply, refusal, or second chase
8. Hold every draft for approval before sending

## Approval gate

Anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. Read-only summaries and drafts may proceed alone.

## Pitfalls

- Treating the sleep window as elastic whenever the evening gets busy; decide exceptions in advance, not at 23:30.
- Chasing on a schedule after the other side has already replied in another thread.
- Accepting a summary as evidence; check the calendar, thread, or confirmation yourself.

## Evidence of done

The agreed wind-down start and the list of items moved to protect it. If Rene cannot produce that, the task is not done, however confident the summary sounds.

## Example request

```text
Weekly Life Review: Run a ten-minute weekly review by text: plans kept, sleep and activity patterns in general terms, open follow-ups, and one change for next week. Show me the result as a short diff or list, flag anything uncertain, and wait for my approval before sending or scheduling anything.
```

## Worked example

Illustrative scenario (invented details): a Sunday-evening review turning a messy week into three priorities and a realistic Monday. The job: Run a ten-minute weekly review by text: plans kept, sleep and activity patterns in general terms, open follow-ups, and one change for next week.

- **Input — Target wake time:** 06:45, including weekends unless an exception is named.
- **Input — Latest acceptable wind-down start:** 22:30 at the latest; screens and work stop then.
- **Input — Which evenings are exceptions:** Friday evening only; every other evening keeps the window.
- **Input — Who owes what:** as written in the brief, with anything missing flagged rather than assumed.

Run: Rene works the method in order — work backwards from the wake time to a wind-down start; then list evening items that cross that line; then move, shorten, or explicitly accept each crossing. The remaining steps (5 more) run only after that checkpoint.

Output (evidence of done): the agreed wind-down start and the list of items moved to protect it. In this scenario that arrives as three priorities, an explicit cut list, and unconfirmed items marked as such, dated and checkable against the source in under a minute.

Boundary in play: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Confirm the final evening shape before reminders are set" goes wrong in that the message/reminder step fires at the wrong time, to the wrong audience, or after the situation has already changed. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of weekly life review.
- **Failure:** Treating the sleep window as elastic whenever the evening gets busy; decide exceptions in advance, not at 23:30. **Recovery:** name the exception or limit in the brief before the run, and check the evidence against the source afterwards — for weekly life review, against target wake time.
- **Failure:** The plan is built on best-case timings and collapses at the first delay. **Recovery:** plan from worst realistic timings, keep one buffer block unbooked, and decide in advance what drops first; in weekly life review specifically, compare the result with the evidence expected (the agreed wind-down start and the list of items moved to protect it) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: the agreed wind-down start and the list of items moved to protect it.
- [ ] Inputs actually used were the ones named (target wake time; latest acceptable wind-down start; which evenings are exceptions) — nothing extra was pulled in.
- [ ] Confirm the cut list is explicit and the remaining load fits the hours available (for weekly life review, against target wake time).
- [ ] Verify unconfirmed items are marked as such, not presented as settled (for weekly life review, against target wake time).
- [ ] Boundary held: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.
- [ ] Uncertain, skipped or guessed items in weekly life review are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Plans affecting other people, money or bookings are proposals until approved/confirmed by those involved — in weekly life review this protects the agreed wind-down start and the list of items moved to protect it.
- Personal context used for planning stays private; shared versions contain only what others need.
- Rest and recovery are planned commitments, not the residue after everything else.
- Skill-specific boundary for weekly life review: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.

## Capability grounding and NOT VERIFIED

Grounding: [Rene capabilities](../../capabilities.md) documents Apple Health categories you choose to share (sleep, steps, workouts, heart rate); [Rene safety and privacy](../../safety-and-privacy.md) sets this boundary: least privilege applied to health data — one Apple Health category at a time, minimised before anything is shared. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: paid pricing, free limits, credits and entitlements are not clearly published on the official website. Confirm the relevant entitlement, limit or behaviour in your own Rene account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

---
Original writing for this unofficial reference under the repository MIT licence. Not affiliated with Rene or its maker; official sources win on conflict. Checked 2026-12-25.
