---
name: travel-day-reminders
description: "Travel Day Reminders skill."
---

# Poke — Travel Day Reminders

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../../README.md](../../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Layered reminders for a travel day built from calendar and confirmation mail.

## When to use it

Use this skill when: layered reminders for a travel day built from calendar and confirmation mail.

## Inputs to give Poke

Trip confirmations, check-in times, documents needed

## Method

1. Anchor reminders to departure, not midnight.
2. Include document and bag checks.
3. Add a leave-home time with buffer.
4. Silence routine digests that day.

## Guardrail

Times in confirmation mail may be local to departure; verify timezone yourself.

## Done when

A travel day with no surprise deadlines.

## Copy-ready starter

```text
Help me with: travel day reminders. Inputs: Trip confirmations, check-in times, documents needed. Ask me before spending, sending, or booking anything. Report back with: a travel day with no surprise deadlines.
```

## Worked example

Illustrative scenario (invented details): a day that looks free in the calendar but is actually full of preparation and travel between commitments. The job: Layered reminders for a travel day built from calendar and confirmation mail.

- **Input — Trip confirmations:** confirmation number plus a screenshot/link that can be checked in under a minute.
- **Input — Check-in times:** the current, dated version from Marina Dental, not last month's copy.
- **Input — Documents needed:** the 12 files added since Monday, named in the brief.

Run: Poke works the method in order — anchor reminders to departure, not midnight; then include document and bag checks; then add a leave-home time with buffer. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): a travel day with no surprise deadlines. In this scenario that arrives as a diff of what moved, what was declined and what still needs confirmation, dated and checkable against the source in under a minute.

Boundary in play: times in confirmation mail may be local to departure; verify timezone yourself. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Anchor reminders to departure, not midnight" goes wrong in that the message/reminder step fires at the wrong time, to the wrong audience, or after the situation has already changed. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of travel day reminders.
- **Failure:** A recurring event is edited for one occurrence and the change propagates to the whole series. **Recovery:** state 'this occurrence only' or 'the series' explicitly and verify the next two occurrences afterwards; for travel day reminders, re-check trip confirmations against the source before re-running.
- **Failure:** A new commitment is added over an existing one because a second calendar was not checked. **Recovery:** name every calendar in scope in the brief and require conflicts to be reported, not silently resolved; here that means pausing travel day reminders and confirming trip confirmations with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: a travel day with no surprise deadlines.
- [ ] Inputs actually used were the ones named (Trip confirmations; check-in times; documents needed) — nothing extra was pulled in.
- [ ] Check that reminders exist and fire before, not at, the moment action is needed (for travel day reminders, against trip confirmations).
- [ ] Open the calendar yourself and check the final shape of the day/week against the agreed plan (for travel day reminders, against trip confirmations).
- [ ] Boundary held: times in confirmation mail may be local to departure; verify timezone yourself.
- [ ] Uncertain, skipped or guessed items in travel day reminders are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Adding, moving or cancelling anything other people rely on waits for your explicit yes, with who is affected named — in travel day reminders this protects a travel day with no surprise deadlines.
- Declines and reschedules carry an alternative or a clear no — never a silent disappearance.
- Private calendar details (health, family, job search) are not shared with attendees or other accounts to explain a conflict.
- Skill-specific boundary for travel day reminders: times in confirmation mail may be local to departure; verify timezone yourself.

## Capability grounding and NOT VERIFIED

Grounding: [Poke capabilities](../../capabilities.md) documents email and calendar management across Google and Microsoft accounts; [Poke safety and privacy](../../safety-and-privacy.md) sets this boundary: approval gates — spending, sending in your name, booking/cancelling and changing account settings require your explicit yes. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: long-term direction after the Cognition acquisition is NOT VERIFIED, and messaging-channel availability depends on platform rules and country. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

[Category index](../README.md) | [Poke overview](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.
