---
name: inbox-to-calendar-conversion
description: "Inbox To Calendar Conversion skill."
---

# Inbox to Calendar Conversion

[Rene overview](../../README.md) | [Skills](../README.md)

Turn email invitations and deadline mentions into proposed calendar entries that wait for confirmation, with source links preserved.

This uses Rene's documented surface: connected calendar, chosen Apple Health categories, and email, notes, reminders, travel changes, and follow-ups per its FAQ.

## When to use it

Use this for the following job: Turn email invitations and deadline mentions into proposed calendar entries that wait for confirmation, with source links preserved. Skip it for emergencies and for anything needing professional advice; Rene is a planning and drafting agent, not an emergency or medical service.

## Inputs to give Rene

- **Email:** which senders matter, decision deadline, tone examples that sound like you.
- **Calendar:** date window, timezone, minimum gap and buffers.

## Workflow

1. Separate decision-needed mail from information-only mail
2. Attach sender, deadline, and one-line summary to each decision
3. Draft replies without sending
4. Present the shortlist in deadline order
5. Read availability with buffers applied, not raw gaps
6. Label every time with its timezone
7. Flag tentative and recurring items separately
8. Offer concrete slots rather than open-ended availability

## Approval gate

Anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. Read-only summaries and drafts may proceed alone.

## Pitfalls

- Letting drafts go out unreviewed because the first ten were fine; sensitivity, not volume, sets the gate.
- Quoting free time that vanishes once travel and transition buffers are added.
- Accepting a summary as evidence; check the calendar, thread, or confirmation yourself.

## Evidence of done

The decision shortlist with drafts held for approval. If Rene cannot produce that, the task is not done, however confident the summary sounds.

## Example request

```text
Inbox to Calendar Conversion: Turn email invitations and deadline mentions into proposed calendar entries that wait for confirmation, with source links preserved. Show me the result as a short diff or list, flag anything uncertain, and wait for my approval before sending or scheduling anything.
```

## Worked example

Illustrative scenario (invented details): a week with two recurring meetings, a deadline on Thursday and a family commitment that cannot move. The job: Turn email invitations and deadline mentions into proposed calendar entries that wait for confirmation, with source links preserved.

- **Input — Which senders matter:** Sam Okafor at Northwind Studio, reached through the address/number already on file.
- **Input — Decision deadline:** Friday 17:00 Europe/London, hard cutoff.
- **Input — Tone examples that sound like you:** short bullet list, plain language, no jargon, decisions first.
- **Input — Date window:** weekdays at 08:30, silent at weekends.

Run: Rene works the method in order — separate decision-needed mail from information-only mail; then attach sender, deadline, and one-line summary to each decision; then draft replies without sending. The remaining steps (5 more) run only after that checkpoint.

Output (evidence of done): the decision shortlist with drafts held for approval. In this scenario that arrives as a diff of what moved, what was declined and what still needs confirmation, dated and checkable against the source in under a minute.

Boundary in play: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Attach sender, deadline, and one-line summary to each decision" goes wrong in that the extraction step silently misses or misreads a field (a date in an attachment, a negated clause, a second page). **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of inbox to calendar conversion.
- **Failure:** Letting drafts go out unreviewed because the first ten were fine; sensitivity, not volume, sets the gate. **Recovery:** name the exception or limit in the brief before the run, and check the evidence against the source afterwards — for inbox to calendar conversion, against which senders matter.
- **Failure:** Buffers for travel and preparation are treated as free time and get booked over. **Recovery:** mark buffers as busy blocks with their purpose named, so they survive later scheduling passes; in inbox to calendar conversion specifically, compare the result with the evidence expected (the decision shortlist with drafts held for approval) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: the decision shortlist with drafts held for approval.
- [ ] Inputs actually used were the ones named (which senders matter; decision deadline; tone examples that sound like you) — nothing extra was pulled in.
- [ ] Open the calendar yourself and check the final shape of the day/week against the agreed plan (for inbox to calendar conversion, against which senders matter).
- [ ] Confirm invitees, timezone and location on anything newly created or moved (for inbox to calendar conversion, against which senders matter).
- [ ] Boundary held: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.
- [ ] Uncertain, skipped or guessed items in inbox to calendar conversion are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Private calendar details (health, family, job search) are not shared with attendees or other accounts to explain a conflict — in inbox to calendar conversion this protects the decision shortlist with drafts held for approval.
- Declines and reschedules carry an alternative or a clear no — never a silent disappearance.
- Adding, moving or cancelling anything other people rely on waits for your explicit yes, with who is affected named.
- Skill-specific boundary for inbox to calendar conversion: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.

## Capability grounding and NOT VERIFIED

This skill relies on calendar availability checks and adding agreed plans, as documented in [Rene capabilities](../../capabilities.md). The governing rule from [Rene safety and privacy](../../safety-and-privacy.md) is: approval gates — sending in your name, writing to the calendar and changing plans for other people wait for your explicit yes.

NOT VERIFIED: paid pricing, free limits, credits and entitlements are not clearly published on the official website. Confirm the relevant entitlement, limit or behaviour in your own Rene account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

---
Original writing for this unofficial reference under the repository MIT licence. Not affiliated with Rene or its maker; official sources win on conflict. Checked 2026-12-25.
