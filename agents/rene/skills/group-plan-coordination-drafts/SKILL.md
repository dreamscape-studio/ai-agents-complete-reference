---
name: group-plan-coordination-drafts
description: "Group Plan Coordination Drafts skill."
---

# Group Plan Coordination Drafts

[Rene overview](../../README.md) | [Skills](../README.md)

Coordinate a group plan by drafting the options poll, collecting constraints, and proposing the slot that fits most people, for the user to send.

This uses Rene's documented surface: connected calendar, chosen Apple Health categories, and email, notes, reminders, travel changes, and follow-ups per its FAQ.

## When to use it

Use this for the following job: Coordinate a group plan by drafting the options poll, collecting constraints, and proposing the slot that fits most people, for the user to send. Skip it for emergencies and for anything needing professional advice; Rene is a planning and drafting agent, not an emergency or medical service.

## Inputs to give Rene

- **Group:** participants and constraints, decision deadline, who sends the final message.

## Workflow

1. Collect constraints before proposing slots
2. Propose at most three concrete options
3. Draft the message for the user to send
4. Record the outcome and set the follow-up if replies stall

## Approval gate

Anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. Read-only summaries and drafts may proceed alone.

## Pitfalls

- Open-ended 'when suits everyone?' messages that generate forty replies and no decision.
- Accepting a summary as evidence; check the calendar, thread, or confirmation yourself.

## Evidence of done

Options, reply deadline, and the draft held for the user. If Rene cannot produce that, the task is not done, however confident the summary sounds.

## Example request

```text
Group Plan Coordination Drafts: Coordinate a group plan by drafting the options poll, collecting constraints, and proposing the slot that fits most people, for the user to send. Show me the result as a short diff or list, flag anything uncertain, and wait for my approval before sending or scheduling anything.
```

## Worked example

Illustrative scenario (invented details): a group chat that needs one clear decision from five busy people before Friday. The job: Coordinate a group plan by drafting the options poll, collecting constraints, and proposing the slot that fits most people, for the user to send.

- **Input — Participants and constraints:** the current, dated version from Northwind Studio, not last month's copy.
- **Input — Decision deadline:** Friday 17:00 Europe/London, hard cutoff.
- **Input — Who sends the final message:** the current, dated version from Helios Labs, not last month's copy.

Run: Rene works the method in order — collect constraints before proposing slots; then propose at most three concrete options; then draft the message for the user to send. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): options, reply deadline, and the draft held for the user. In this scenario that arrives as a numbered set of drafts, each labelled with recipient and intended send time, dated and checkable against the source in under a minute.

Boundary in play: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Collect constraints before proposing slots" goes wrong in that the extraction step silently misses or misreads a field (a date in an attachment, a negated clause, a second page). **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of group plan coordination drafts.
- **Failure:** Open-ended 'when suits everyone?' messages that generate forty replies and no decision. **Recovery:** name the exception or limit in the brief before the run, and check the evidence against the source afterwards — for group plan coordination drafts, against participants and constraints.
- **Failure:** Context from one thread leaks into a message to a different person. **Recovery:** name the recipient and the source thread in the brief, and read the draft as if you were the recipient before approving; in group plan coordination drafts specifically, compare the result with the evidence expected (options, reply deadline, and the draft held for the user) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: options, reply deadline, and the draft held for the user.
- [ ] Inputs actually used were the ones named (participants and constraints; decision deadline; who sends the final message) — nothing extra was pulled in.
- [ ] Check that no other thread received a copy, forward or summary of this exchange (for group plan coordination drafts, against participants and constraints).
- [ ] Read the exact final draft once as the recipient: recipient, commitment, date and tone all as intended (for group plan coordination drafts, against participants and constraints).
- [ ] Boundary held: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.
- [ ] Uncertain, skipped or guessed items in group plan coordination drafts are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Nothing is sent in your name without your explicit yes on the exact text; silence or an emoji is not approval — in group plan coordination drafts this protects options, reply deadline, and the draft held for the user.
- Private details from other threads, health or money context, and third-party personal data stay out of drafts unless you put them there.
- Chasing stops at the ceiling you set — frequency, tone and final step are decided before the first message, not improvised.
- Skill-specific boundary for group plan coordination drafts: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.

## Capability grounding and NOT VERIFIED

Documented basis: drafting messages and next steps for review before sensitive actions (see [Rene capabilities](../../capabilities.md)), bounded by this rule in [Rene safety and privacy](../../safety-and-privacy.md): approval gates — sending in your name, writing to the calendar and changing plans for other people wait for your explicit yes.

NOT VERIFIED: outputs can be incomplete or inaccurate and are not a substitute for medical, legal, financial, safety or emergency advice. Confirm the relevant entitlement, limit or behaviour in your own Rene account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

---
Original writing for this unofficial reference under the repository MIT licence. Not affiliated with Rene or its maker; official sources win on conflict. Checked 2026-12-25.
