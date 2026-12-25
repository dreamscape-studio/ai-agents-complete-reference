---
name: invite-triage
description: "Invite Triage skill."
---

# Poke — Invite Triage

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../../README.md](../../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Sort incoming invites into accept, decline, and decide, with reasons from your rules.

## When to use it

Use this skill when: sort incoming invites into accept, decline, and decide, with reasons from your rules.

## Inputs to give Poke

Accept rules, decline rules, VIP organisers

## Method

1. Write accept/decline criteria once.
2. Ask for a daily invite summary, not instant alerts.
3. Approve declines in batch.
4. Never auto-accept anything with travel.

## Guardrail

An invite is a claim on your time; triage is not acceptance.

## Done when

Invites decided deliberately, in minutes.

## Copy-ready starter

```text
Help me with: invite triage. Inputs: Accept rules, decline rules, VIP organisers. Ask me before spending, sending, or booking anything. Report back with: invites decided deliberately, in minutes.
```

## Worked example

Illustrative scenario (invented details): a family visit booked around a fixed event, with one traveller arriving a day after the others. The job: Sort incoming invites into accept, decline, and decide, with reasons from your rules.

- **Input — Accept rules:** the written rules in the brief; anything ambiguous is queued, not guessed.
- **Input — Decline rules:** the written rules in the brief; anything ambiguous is queued, not guessed (for decline rules specifically, re-checked at run time).
- **Input — VIP organisers:** as written in the brief, with anything missing flagged rather than assumed.

Run: Poke works the method in order — write accept/decline criteria once; then ask for a daily invite summary, not instant alerts; then approve declines in batch. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): invites decided deliberately, in minutes. In this scenario that arrives as a dated timeline with every time's timezone named and anchors re-confirmed, dated and checkable against the source in under a minute.

Boundary in play: an invite is a claim on your time; triage is not acceptance. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Write accept/decline criteria once" goes wrong in that the drafting step produces fluent text with one wrong fact (name, date, amount) that reads as authoritative. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of invite triage.
- **Failure:** A plan assumes a connection, check-in window or transfer that the actual booking does not allow. **Recovery:** rebuild the timeline from the confirmation documents, not from the summary, and flag any gap under the safe minimum; here that means pausing invite triage and confirming accept rules with the owner before continuing.
- **Failure:** A change to one leg silently invalidates the hotel, ride or meeting anchored to the old time. **Recovery:** list everything anchored to the changed time and re-confirm each anchor explicitly; in invite triage specifically, compare the result with the evidence expected (invites decided deliberately, in minutes) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: invites decided deliberately, in minutes.
- [ ] Inputs actually used were the ones named (Accept rules; decline rules; VIP organisers) — nothing extra was pulled in.
- [ ] Confirm cancellation/change terms for anything prepaid, in writing, before the trip starts (for invite triage, against accept rules).
- [ ] Check that every anchored item (ride, hotel, meeting) still fits the final arrival/departure times (for invite triage, against accept rules).
- [ ] Boundary held: an invite is a claim on your time; triage is not acceptance.
- [ ] Uncertain, skipped or guessed items in invite triage are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Keep your own copies of confirmations outside the agent so a service outage on travel day cannot strand you — in invite triage this protects invites decided deliberately, in minutes.
- Passport, ID and payment details never go into chat; share only the minimum a booking step actually needs, through the provider's own flow.
- Bookings, cancellations and changes that cost money wait for explicit approval with the fare rules shown.
- Skill-specific boundary for invite triage: an invite is a claim on your time; triage is not acceptance.

## Capability grounding and NOT VERIFIED

Grounding: [Poke capabilities](../../capabilities.md) documents messaging-native delegation with inbox/calendar watching and proactive messages; [Poke safety and privacy](../../safety-and-privacy.md) sets this boundary: approval gates — spending, sending in your name, booking/cancelling and changing account settings require your explicit yes. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: long-term direction after the Cognition acquisition is NOT VERIFIED, and messaging-channel availability depends on platform rules and country. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

[Category index](../README.md) | [Poke overview](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.
