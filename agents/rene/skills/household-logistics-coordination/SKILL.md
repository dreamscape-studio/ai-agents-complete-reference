---
name: household-logistics-coordination
description: "Household Logistics Coordination skill."
---

# Household Logistics Coordination

[Rene overview](../../README.md) | [Skills](../README.md)

Coordinate shared household logistics (shopping windows, chores, pickups) through drafts and reminders the user approves before anyone is messaged.

Rene is reached by text — Messages, WhatsApp, or Telegram — so this works best as a short, explicit exchange rather than a long document.

## When to use it

Use this for the following job: Coordinate shared household logistics (shopping windows, chores, pickups) through drafts and reminders the user approves before anyone is messaged. Skip it for emergencies and for anything needing professional advice; Rene is a planning and drafting agent, not an emergency or medical service.

## Inputs to give Rene

- **Reminder:** trigger time, wording that prompts action, escalation and stop.
- **Household:** shared tasks, who owns each, shopping or pickup windows.

## Workflow

1. Tie the reminder to preparation or departure, not the event start
2. Write wording that names the next physical action
3. Cap the chain at two nudges plus a summary
4. Stop the chain the moment the task is done or dropped
5. List shared logistics with owners, not just tasks
6. Batch errands around fixed anchors
7. Draft the coordination message for approval
8. Close the loop when each item is confirmed done

## Approval gate

Anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. Read-only summaries and drafts may proceed alone.

## Pitfalls

- Reminder chains that nag identically until they are muted and then missed when it matters.
- Coordinating tasks without owners, so everyone assumes someone else has it.
- Accepting a summary as evidence; check the calendar, thread, or confirmation yourself.

## Evidence of done

The chain timings, wording, and stop condition. If Rene cannot produce that, the task is not done, however confident the summary sounds.

## Example request

```text
Household Logistics Coordination: Coordinate shared household logistics (shopping windows, chores, pickups) through drafts and reminders the user approves before anyone is messaged. Show me the result as a short diff or list, flag anything uncertain, and wait for my approval before sending or scheduling anything.
```

## Worked example

Illustrative scenario (invented details): a group chat that needs one clear decision from five busy people before Friday. The job: Coordinate shared household logistics (shopping windows, chores, pickups) through drafts and reminders the user approves before anyone is messaged.

- **Input — Trigger time:** every Monday 09:00, plus a manual run on request.
- **Input — Wording that prompts action:** alert only, no draft or booking, until the first week proves precision.
- **Input — Escalation and stop:** the narrow version covering Omar Haddad's items only, widened later if it works.
- **Input — Shared tasks:** as written in the brief, with anything missing flagged rather than assumed.

Run: Rene works the method in order — tie the reminder to preparation or departure, not the event start; then write wording that names the next physical action; then cap the chain at two nudges plus a summary. The remaining steps (5 more) run only after that checkpoint.

Output (evidence of done): the chain timings, wording, and stop condition. In this scenario that arrives as the exact draft text plus who it goes to and what decision it asks for, dated and checkable against the source in under a minute.

Boundary in play: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Tie the reminder to preparation or departure, not the event start" goes wrong in that the message/reminder step fires at the wrong time, to the wrong audience, or after the situation has already changed. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of household logistics coordination.
- **Failure:** Reminder chains that nag identically until they are muted and then missed when it matters. **Recovery:** name the exception or limit in the brief before the run, and check the evidence against the source afterwards — for household logistics coordination, against trigger time.
- **Failure:** A draft is sent in your name with a commitment, date or tone you never approved. **Recovery:** keep drafts unsent by default; approval must cover the exact final wording, not an earlier version of it; in household logistics coordination specifically, compare the result with the evidence expected (the chain timings, wording, and stop condition) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: the chain timings, wording, and stop condition.
- [ ] Inputs actually used were the ones named (trigger time; wording that prompts action; escalation and stop) — nothing extra was pulled in.
- [ ] Confirm the send actually happened (or deliberately did not) in the thread itself, not from a summary (for household logistics coordination, against trigger time).
- [ ] Read the exact final draft once as the recipient: recipient, commitment, date and tone all as intended (for household logistics coordination, against trigger time).
- [ ] Boundary held: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.
- [ ] Uncertain, skipped or guessed items in household logistics coordination are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Chasing stops at the ceiling you set — frequency, tone and final step are decided before the first message, not improvised — in household logistics coordination this protects the chain timings, wording, and stop condition.
- Nothing is sent in your name without your explicit yes on the exact text; silence or an emoji is not approval.
- Private details from other threads, health or money context, and third-party personal data stay out of drafts unless you put them there.
- Skill-specific boundary for household logistics coordination: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.

## Capability grounding and NOT VERIFIED

This skill relies on chat and voice requests, summaries/artifacts, and task scheduling/management by text (Messages, WhatsApp or Telegram), as documented in [Rene capabilities](../../capabilities.md). The governing rule from [Rene safety and privacy](../../safety-and-privacy.md) is: approval gates — sending in your name, writing to the calendar and changing plans for other people wait for your explicit yes.

NOT VERIFIED: features vary by platform, plan, region, device permissions and connected accounts — confirm in your own account. Confirm the relevant entitlement, limit or behaviour in your own Rene account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

---
Original writing for this unofficial reference under the repository MIT licence. Not affiliated with Rene or its maker; official sources win on conflict. Checked 2026-12-25.
