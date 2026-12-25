---
name: offline-fallback-planning
description: "Offline Fallback Planning skill."
---

# Offline Fallback Planning

[Rene overview](../../README.md) | [Skills](../README.md)

Keep a fallback for days the messaging channel or a connection is down: today's plan exported, key reminders duplicated locally.

Rene is reached by text — Messages, WhatsApp, or Telegram — so this works best as a short, explicit exchange rather than a long document.

## When to use it

Use this for the following job: Keep a fallback for days the messaging channel or a connection is down: today's plan exported, key reminders duplicated locally. Skip it for emergencies and for anything needing professional advice; Rene is a planning and drafting agent, not an emergency or medical service.

## Inputs to give Rene

- **Reminder:** trigger time, wording that prompts action, escalation and stop.
- **Channel:** current channel, standing rules to re-state, where confirmations live.

## Workflow

1. Tie the reminder to preparation or departure, not the event start
2. Write wording that names the next physical action
3. Cap the chain at two nudges plus a summary
4. Stop the chain the moment the task is done or dropped
5. Export or copy standing rules before switching
6. Re-state rules on the new channel and get a repeat-back
7. Run one low-stakes task to test continuity
8. Keep confirmations outside the thread

## Approval gate

Anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. Read-only summaries and drafts may proceed alone.

## Pitfalls

- Reminder chains that nag identically until they are muted and then missed when it matters.
- Assuming memory and rules follow you across Messages, WhatsApp, and Telegram; continuity is NOT VERIFIED.
- Accepting a summary as evidence; check the calendar, thread, or confirmation yourself.

## Evidence of done

The chain timings, wording, and stop condition. If Rene cannot produce that, the task is not done, however confident the summary sounds.

## Example request

```text
Offline Fallback Planning: Keep a fallback for days the messaging channel or a connection is down: today's plan exported, key reminders duplicated locally. Show me the result as a short diff or list, flag anything uncertain, and wait for my approval before sending or scheduling anything.
```

## Worked example

Illustrative scenario (invented details): a week with two recurring meetings, a deadline on Thursday and a family commitment that cannot move. The job: Keep a fallback for days the messaging channel or a connection is down: today's plan exported, key reminders duplicated locally.

- **Input — Trigger time:** the next 14 days only, then review.
- **Input — Wording that prompts action:** alert only, no draft or booking, until the first week proves precision.
- **Input — Escalation and stop:** as written in the brief, with anything missing flagged rather than assumed.
- **Input — Current channel:** the existing thread with the named participants; no new group created.

Run: Rene works the method in order — tie the reminder to preparation or departure, not the event start; then write wording that names the next physical action; then cap the chain at two nudges plus a summary. The remaining steps (5 more) run only after that checkpoint.

Output (evidence of done): the chain timings, wording, and stop condition. In this scenario that arrives as the final shape of the day/week as a list, with conflicts and buffers named, dated and checkable against the source in under a minute.

Boundary in play: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Tie the reminder to preparation or departure, not the event start" goes wrong in that the message/reminder step fires at the wrong time, to the wrong audience, or after the situation has already changed. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of offline fallback planning.
- **Failure:** Reminder chains that nag identically until they are muted and then missed when it matters. **Recovery:** name the exception or limit in the brief before the run, and check the evidence against the source afterwards — for offline fallback planning, against trigger time.
- **Failure:** A recurring event is edited for one occurrence and the change propagates to the whole series. **Recovery:** state 'this occurrence only' or 'the series' explicitly and verify the next two occurrences afterwards; in offline fallback planning specifically, compare the result with the evidence expected (the chain timings, wording, and stop condition) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: the chain timings, wording, and stop condition.
- [ ] Inputs actually used were the ones named (trigger time; wording that prompts action; escalation and stop) — nothing extra was pulled in.
- [ ] Confirm invitees, timezone and location on anything newly created or moved (for offline fallback planning, against trigger time).
- [ ] Open the calendar yourself and check the final shape of the day/week against the agreed plan (for offline fallback planning, against trigger time).
- [ ] Boundary held: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.
- [ ] Uncertain, skipped or guessed items in offline fallback planning are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Adding, moving or cancelling anything other people rely on waits for your explicit yes, with who is affected named — in offline fallback planning this protects the chain timings, wording, and stop condition.
- Private calendar details (health, family, job search) are not shared with attendees or other accounts to explain a conflict.
- Declines and reschedules carry an alternative or a clear no — never a silent disappearance.
- Skill-specific boundary for offline fallback planning: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.

## Capability grounding and NOT VERIFIED

Grounding: [Rene capabilities](../../capabilities.md) documents chat and voice requests, summaries/artifacts, and task scheduling/management by text (Messages, WhatsApp or Telegram); [Rene safety and privacy](../../safety-and-privacy.md) sets this boundary: least privilege — read-only before write, one account at a time, narrow scopes, revoke what you stop using. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: features vary by platform, plan, region, device permissions and connected accounts — confirm in your own account. Confirm the relevant entitlement, limit or behaviour in your own Rene account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

---
Original writing for this unofficial reference under the repository MIT licence. Not affiliated with Rene or its maker; official sources win on conflict. Checked 2026-12-25.
