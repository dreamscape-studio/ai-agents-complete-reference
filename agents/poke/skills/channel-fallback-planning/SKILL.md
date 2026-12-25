---
name: channel-fallback-planning
description: "Channel Fallback Planning skill."
---

# Poke — Channel Fallback Planning

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../../README.md](../../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Keep a second route when your main messaging channel is unavailable, travelling, or rate-limited by platform rules.

## When to use it

Use this skill when: keep a second route when your main messaging channel is unavailable, travelling, or rate-limited by platform rules.

## Inputs to give Poke

Primary channel, backup channel, country of use

## Method

1. Confirm which channels your account actually supports.
2. Test the backup with a harmless reminder.
3. Write down how open watches move across channels.
4. Keep account settings access on poke.com separate.

## Guardrail

Channel availability varies by country and platform rules; NOT VERIFIED for any specific country here.

## Done when

A tested fallback, not an assumed one.

## Copy-ready starter

```text
Help me with: channel fallback planning. Inputs: Primary channel, backup channel, country of use. Ask me before spending, sending, or booking anything. Report back with: a tested fallback, not an assumed one.
```

## Worked example

Illustrative scenario (invented details): connecting a second mailbox and a calendar to an agent that already has one account, without widening access by accident. The job: Keep a second route when your main messaging channel is unavailable, travelling, or rate-limited by platform rules.

- **Input — Primary channel:** the existing thread with the named participants; no new group created.
- **Input — Backup channel:** the existing thread with the named participants; no new group created (for backup channel specifically, re-checked at run time).
- **Input — Country of use:** the narrow version covering Sam Okafor's items only, widened later if it works.

Run: Poke works the method in order — confirm which channels your account actually supports; then test the backup with a harmless reminder; then write down how open watches move across channels. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): a tested fallback, not an assumed one. In this scenario that arrives as a register entry: what is connected, with what scope, since when, and how to revoke it, dated and checkable against the source in under a minute.

Boundary in play: channel availability varies by country and platform rules; NOT VERIFIED for any specific country here. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Test the backup with a harmless reminder" goes wrong in that the message/reminder step fires at the wrong time, to the wrong audience, or after the situation has already changed. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of channel fallback planning.
- **Failure:** A dormant connection or old session stays live after the work it was for has ended. **Recovery:** keep a register of connections with dates, and revoke anything unused at each review; here that means pausing channel fallback planning and confirming primary channel with the owner before continuing.
- **Failure:** Export or exit is assumed possible but the data comes out incomplete or in an unusable form. **Recovery:** run the export before you depend on it and open the result to confirm it is complete and readable; for channel fallback planning, re-check primary channel against the source before re-running.

## Verification checklist

- [ ] Evidence exists and matches the brief: a tested fallback, not an assumed one.
- [ ] Inputs actually used were the ones named (Primary channel; backup channel; country of use) — nothing extra was pulled in.
- [ ] Confirm a revoked connection actually fails when tested, rather than trusting the settings screen (for channel fallback planning, against primary channel).
- [ ] List active connections/sessions in the service itself and match them against your register (for channel fallback planning, against primary channel).
- [ ] Boundary held: channel availability varies by country and platform rules; NOT VERIFIED for any specific country here.
- [ ] Uncertain, skipped or guessed items in channel fallback planning are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Passwords, one-time codes and recovery keys never go into chat, prompts or shared documents — in channel fallback planning this protects a tested fallback, not an assumed one.
- Least privilege by default: read-only before write, one account at a time, narrow scopes, revoke what you stop using.
- Keep your own register of what is connected and your own copies of critical records, so exit is always possible.
- Skill-specific boundary for channel fallback planning: channel availability varies by country and platform rules; NOT VERIFIED for any specific country here.

## Capability grounding and NOT VERIFIED

Documented basis: messaging-native delegation with inbox/calendar watching and proactive messages (see [Poke capabilities](../../capabilities.md)), bounded by this rule in [Poke safety and privacy](../../safety-and-privacy.md): approval gates — spending, sending in your name, booking/cancelling and changing account settings require your explicit yes.

NOT VERIFIED: web browsing and purchase checkout are outside the documented boundary used here — prepare the decision with Poke and complete payment yourself. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

[Category index](../README.md) | [Poke overview](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.
