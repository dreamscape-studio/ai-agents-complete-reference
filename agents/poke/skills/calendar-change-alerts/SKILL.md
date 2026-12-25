---
name: calendar-change-alerts
description: "Calendar Change Alerts skill."
---

# Poke — Calendar Change Alerts

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../../README.md](../../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Get messaged when an event you care about moves, shrinks, or disappears.

## When to use it

Use this skill when: get messaged when an event you care about moves, shrinks, or disappears.

## Inputs to give Poke

Watched events or organisers, alert threshold

## Method

1. Watch by organiser for important series.
2. Alert on move/cancel, not on description edits.
3. Include old and new time in the alert.
4. Ask what the change breaks downstream.

## Guardrail

Alerting on every edit trains ignoring; threshold matters.

## Done when

No silent schedule changes.

## Copy-ready starter

```text
Help me with: calendar change alerts. Inputs: Watched events or organisers, alert threshold. Ask me before spending, sending, or booking anything. Report back with: no silent schedule changes.
```

## Worked example

Illustrative scenario (invented details): a day that looks free in the calendar but is actually full of preparation and travel between commitments. The job: Get messaged when an event you care about moves, shrinks, or disappears.

- **Input — Watched events or organisers:** as written in the brief, with anything missing flagged rather than assumed.
- **Input — Alert threshold:** the written rules in the brief; anything ambiguous is queued, not guessed.

Run: Poke works the method in order — watch by organiser for important series; then alert on move/cancel, not on description edits; then include old and new time in the alert. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): no silent schedule changes. In this scenario that arrives as the final shape of the day/week as a list, with conflicts and buffers named, dated and checkable against the source in under a minute.

Boundary in play: alerting on every edit trains ignoring; threshold matters. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Watch by organiser for important series" goes wrong in that the watching step goes quiet — the trigger, account or allowance failed silently and absence of alerts reads as 'all clear'. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of calendar change alerts.
- **Failure:** Buffers for travel and preparation are treated as free time and get booked over. **Recovery:** mark buffers as busy blocks with their purpose named, so they survive later scheduling passes; here that means pausing calendar change alerts and confirming watched events or organisers with the owner before continuing.
- **Failure:** A recurring event is edited for one occurrence and the change propagates to the whole series. **Recovery:** state 'this occurrence only' or 'the series' explicitly and verify the next two occurrences afterwards; here that means pausing calendar change alerts and confirming watched events or organisers with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: no silent schedule changes.
- [ ] Inputs actually used were the ones named (Watched events or organisers; alert threshold) — nothing extra was pulled in.
- [ ] Open the calendar yourself and check the final shape of the day/week against the agreed plan (for calendar change alerts, against watched events or organisers).
- [ ] Confirm invitees, timezone and location on anything newly created or moved (for calendar change alerts, against watched events or organisers).
- [ ] Boundary held: alerting on every edit trains ignoring; threshold matters.
- [ ] Uncertain, skipped or guessed items in calendar change alerts are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Adding, moving or cancelling anything other people rely on waits for your explicit yes, with who is affected named — in calendar change alerts this protects no silent schedule changes.
- Declines and reschedules carry an alternative or a clear no — never a silent disappearance.
- Private calendar details (health, family, job search) are not shared with attendees or other accounts to explain a conflict.
- Skill-specific boundary for calendar change alerts: alerting on every edit trains ignoring; threshold matters.

## Capability grounding and NOT VERIFIED

This skill relies on email and calendar management across Google and Microsoft accounts, as documented in [Poke capabilities](../../capabilities.md). The governing rule from [Poke safety and privacy](../../safety-and-privacy.md) is: approval gates — spending, sending in your name, booking/cancelling and changing account settings require your explicit yes.

NOT VERIFIED: long-term direction after the Cognition acquisition is NOT VERIFIED, and messaging-channel availability depends on platform rules and country. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

[Category index](../README.md) | [Poke overview](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.
