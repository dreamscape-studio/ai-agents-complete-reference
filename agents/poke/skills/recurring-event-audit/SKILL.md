---
name: recurring-event-audit
description: "Recurring Event Audit skill."
---

# Poke — Recurring Event Audit

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../../README.md](../../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Quarterly audit of recurring events: keep, shorten, or kill, based on actual attendance and value.

## When to use it

Use this skill when: quarterly audit of recurring events: keep, shorten, or kill, based on actual attendance and value.

## Inputs to give Poke

Recurring list, last attended, purpose

## Method

1. List every recurring event with owner.
2. Flag ones you keep skipping.
3. Draft cancellation or shortening notes.
4. Re-audit after role changes.

## Guardrail

Do not cancel shared events by message without telling the owner.

## Done when

A calendar that reflects current commitments.

## Copy-ready starter

```text
Help me with: recurring event audit. Inputs: Recurring list, last attended, purpose. Ask me before spending, sending, or booking anything. Report back with: a calendar that reflects current commitments.
```

## Worked example

Illustrative scenario (invented details): a week with two recurring meetings, a deadline on Thursday and a family commitment that cannot move. The job: Quarterly audit of recurring events: keep, shorten, or kill, based on actual attendance and value.

- **Input — Recurring list:** the current list of 8 items, frozen at the start of the run.
- **Input — Last attended:** as written in the brief, with anything missing flagged rather than assumed.
- **Input — Purpose:** the narrow version covering Omar Haddad's items only, widened later if it works.

Run: Poke works the method in order — list every recurring event with owner; then flag ones you keep skipping; then draft cancellation or shortening notes. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): a calendar that reflects current commitments. In this scenario that arrives as a diff of what moved, what was declined and what still needs confirmation, dated and checkable against the source in under a minute.

Boundary in play: do not cancel shared events by message without telling the owner. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Draft cancellation or shortening notes" goes wrong in that the drafting step produces fluent text with one wrong fact (name, date, amount) that reads as authoritative. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of recurring event audit.
- **Failure:** A deadline is tracked as a date with no time or timezone, so the reminder fires after the real cutoff. **Recovery:** record deadlines with time and timezone, and set the reminder backwards from the cutoff, not forwards from today; here that means pausing recurring event audit and confirming recurring list with the owner before continuing.
- **Failure:** A new commitment is added over an existing one because a second calendar was not checked. **Recovery:** name every calendar in scope in the brief and require conflicts to be reported, not silently resolved; in recurring event audit specifically, compare the result with the evidence expected (a calendar that reflects current commitments) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: a calendar that reflects current commitments.
- [ ] Inputs actually used were the ones named (Recurring list; last attended; purpose) — nothing extra was pulled in.
- [ ] Check that reminders exist and fire before, not at, the moment action is needed (for recurring event audit, against recurring list).
- [ ] Open the calendar yourself and check the final shape of the day/week against the agreed plan (for recurring event audit, against recurring list).
- [ ] Boundary held: do not cancel shared events by message without telling the owner.
- [ ] Uncertain, skipped or guessed items in recurring event audit are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Private calendar details (health, family, job search) are not shared with attendees or other accounts to explain a conflict — in recurring event audit this protects a calendar that reflects current commitments.
- Declines and reschedules carry an alternative or a clear no — never a silent disappearance.
- Adding, moving or cancelling anything other people rely on waits for your explicit yes, with who is affected named.
- Skill-specific boundary for recurring event audit: do not cancel shared events by message without telling the owner.

## Capability grounding and NOT VERIFIED

This skill relies on messaging-native delegation with inbox/calendar watching and proactive messages, as documented in [Poke capabilities](../../capabilities.md). The governing rule from [Poke safety and privacy](../../safety-and-privacy.md) is: approval gates — spending, sending in your name, booking/cancelling and changing account settings require your explicit yes.

NOT VERIFIED: long-term direction after the Cognition acquisition is NOT VERIFIED, and messaging-channel availability depends on platform rules and country. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

[Category index](../README.md) | [Poke overview](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.
