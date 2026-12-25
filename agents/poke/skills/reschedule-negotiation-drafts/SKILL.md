---
name: reschedule-negotiation-drafts
description: "Reschedule Negotiation Drafts skill."
---

# Poke — Reschedule Negotiation Drafts

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../../README.md](../../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Draft reschedule messages that offer real alternatives from your calendar, not vague apologies.

## When to use it

Use this skill when: draft reschedule messages that offer real alternatives from your calendar, not vague apologies.

## Inputs to give Poke

Event to move, windows you can offer, tone

## Method

1. Ask Poke to propose three concrete slots.
2. Check slots against focus blocks.
3. Approve the exact draft before sending.
4. Confirm the new time lands on the calendar.

## Guardrail

Offering a slot you cannot honour twice destroys trust faster than cancelling.

## Done when

Reschedules that close in one exchange.

## Copy-ready starter

```text
Help me with: reschedule negotiation drafts. Inputs: Event to move, windows you can offer, tone. Ask me before spending, sending, or booking anything. Report back with: reschedules that close in one exchange.
```

## Worked example

Illustrative scenario (invented details): a day that looks free in the calendar but is actually full of preparation and travel between commitments. The job: Draft reschedule messages that offer real alternatives from your calendar, not vague apologies.

- **Input — Event to move:** the narrow version covering Jonas Weber's items only, widened later if it works.
- **Input — Windows you can offer, tone:** the next 14 days only, then review.

Run: Poke works the method in order — ask Poke to propose three concrete slots; then check slots against focus blocks; then approve the exact draft before sending. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): reschedules that close in one exchange. In this scenario that arrives as the final shape of the day/week as a list, with conflicts and buffers named, dated and checkable against the source in under a minute.

Boundary in play: offering a slot you cannot honour twice destroys trust faster than cancelling. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Approve the exact draft before sending" goes wrong in that the drafting step produces fluent text with one wrong fact (name, date, amount) that reads as authoritative. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of reschedule negotiation drafts.
- **Failure:** A deadline is tracked as a date with no time or timezone, so the reminder fires after the real cutoff. **Recovery:** record deadlines with time and timezone, and set the reminder backwards from the cutoff, not forwards from today; here that means pausing reschedule negotiation drafts and confirming event to move with the owner before continuing.
- **Failure:** A new commitment is added over an existing one because a second calendar was not checked. **Recovery:** name every calendar in scope in the brief and require conflicts to be reported, not silently resolved; for reschedule negotiation drafts, re-check event to move against the source before re-running.

## Verification checklist

- [ ] Evidence exists and matches the brief: reschedules that close in one exchange.
- [ ] Inputs actually used were the ones named (Event to move; windows you can offer, tone) — nothing extra was pulled in.
- [ ] Check that reminders exist and fire before, not at, the moment action is needed (for reschedule negotiation drafts, against event to move).
- [ ] Open the calendar yourself and check the final shape of the day/week against the agreed plan (for reschedule negotiation drafts, against event to move).
- [ ] Boundary held: offering a slot you cannot honour twice destroys trust faster than cancelling.
- [ ] Uncertain, skipped or guessed items in reschedule negotiation drafts are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Private calendar details (health, family, job search) are not shared with attendees or other accounts to explain a conflict — in reschedule negotiation drafts this protects reschedules that close in one exchange.
- Declines and reschedules carry an alternative or a clear no — never a silent disappearance.
- Adding, moving or cancelling anything other people rely on waits for your explicit yes, with who is affected named.
- Skill-specific boundary for reschedule negotiation drafts: offering a slot you cannot honour twice destroys trust faster than cancelling.

## Capability grounding and NOT VERIFIED

This skill relies on email and calendar management across Google and Microsoft accounts, as documented in [Poke capabilities](../../capabilities.md). The governing rule from [Poke safety and privacy](../../safety-and-privacy.md) is: approval gates — spending, sending in your name, booking/cancelling and changing account settings require your explicit yes.

NOT VERIFIED: free/Pro allowances are not published as exact numeric quotas, and after the allowance Poke continues in a lighter/slower mode. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

[Category index](../README.md) | [Poke overview](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.
