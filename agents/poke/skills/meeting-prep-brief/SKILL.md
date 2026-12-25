---
name: meeting-prep-brief
description: "Meeting Prep Brief skill."
---

# Poke — Meeting Prep Brief

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../../README.md](../../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

A short brief before a meeting: who, last thread, open promises, and your goal.

## When to use it

Use this skill when: a short brief before a meeting: who, last thread, open promises, and your goal.

## Inputs to give Poke

Meeting, attendees, related mail threads

## Method

1. Request the brief the evening before.
2. Ask for open promises from mail, quoted.
3. State your goal in one sentence.
4. Keep it to five bullets.

## Guardrail

Prep briefs must not invent attendee roles or history; mark unknowns.

## Done when

Walking in knowing what you promised.

## Copy-ready starter

```text
Help me with: meeting prep brief. Inputs: Meeting, attendees, related mail threads. Ask me before spending, sending, or booking anything. Report back with: walking in knowing what you promised.
```

## Worked example

Illustrative scenario (invented details): a day that looks free in the calendar but is actually full of preparation and travel between commitments. The job: A short brief before a meeting: who, last thread, open promises, and your goal.

- **Input — Meeting:** the current, dated version from Alder & Co., not last month's copy.
- **Input — Attendees:** Priya Nair at Alder & Co., reached through the address/number already on file.
- **Input — Related mail threads:** the existing thread with the named participants; no new group created.

Run: Poke works the method in order — request the brief the evening before; then ask for open promises from mail, quoted; then state your goal in one sentence. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): walking in knowing what you promised. In this scenario that arrives as the final shape of the day/week as a list, with conflicts and buffers named, dated and checkable against the source in under a minute.

Boundary in play: prep briefs must not invent attendee roles or history; mark unknowns. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Buffers for travel and preparation are treated as free time and get booked over. **Recovery:** mark buffers as busy blocks with their purpose named, so they survive later scheduling passes; for meeting prep brief, re-check meeting against the source before re-running.
- **Failure:** A recurring event is edited for one occurrence and the change propagates to the whole series. **Recovery:** state 'this occurrence only' or 'the series' explicitly and verify the next two occurrences afterwards; in meeting prep brief specifically, compare the result with the evidence expected (walking in knowing what you promised) and treat any mismatch as this failure.
- **Failure:** A deadline is tracked as a date with no time or timezone, so the reminder fires after the real cutoff. **Recovery:** record deadlines with time and timezone, and set the reminder backwards from the cutoff, not forwards from today; for meeting prep brief, re-check meeting against the source before re-running.

## Verification checklist

- [ ] Evidence exists and matches the brief: walking in knowing what you promised.
- [ ] Inputs actually used were the ones named (Meeting; attendees; related mail threads) — nothing extra was pulled in.
- [ ] Check that reminders exist and fire before, not at, the moment action is needed (for meeting prep brief, against meeting).
- [ ] Open the calendar yourself and check the final shape of the day/week against the agreed plan (for meeting prep brief, against meeting).
- [ ] Boundary held: prep briefs must not invent attendee roles or history; mark unknowns.
- [ ] Uncertain, skipped or guessed items in meeting prep brief are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Private calendar details (health, family, job search) are not shared with attendees or other accounts to explain a conflict — in meeting prep brief this protects walking in knowing what you promised.
- Adding, moving or cancelling anything other people rely on waits for your explicit yes, with who is affected named.
- Declines and reschedules carry an alternative or a clear no — never a silent disappearance.
- Skill-specific boundary for meeting prep brief: prep briefs must not invent attendee roles or history; mark unknowns.

## Capability grounding and NOT VERIFIED

Grounding: [Poke capabilities](../../capabilities.md) documents email and calendar management across Google and Microsoft accounts; [Poke safety and privacy](../../safety-and-privacy.md) sets this boundary: approval gates — spending, sending in your name, booking/cancelling and changing account settings require your explicit yes. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: free/Pro allowances are not published as exact numeric quotas, and after the allowance Poke continues in a lighter/slower mode. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

[Category index](../README.md) | [Poke overview](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.
