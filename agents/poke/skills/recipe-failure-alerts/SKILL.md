---
name: recipe-failure-alerts
description: "Recipe Failure Alerts skill."
---

# Poke — Recipe Failure Alerts

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../../README.md](../../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Make failed automations report themselves instead of silently stopping.

## When to use it

Use this skill when: make failed automations report themselves instead of silently stopping.

## Inputs to give Poke

Each Recipe, expected cadence, failure message format

## Method

1. Ask for a heartbeat or last-run line in digests.
2. Define 'silent for too long' per Recipe.
3. Require error text, not 'something went wrong'.
4. Decide retry vs stop per Recipe.

## Guardrail

A watch that died quietly is worse than no watch.

## Done when

Failures you learn about the same day.

## Copy-ready starter

```text
Help me with: recipe failure alerts. Inputs: Each Recipe, expected cadence, failure message format. Ask me before spending, sending, or booking anything. Report back with: failures you learn about the same day.
```

## Worked example

Illustrative scenario (invented details): three background automations competing for the same allowance in a busy week. The job: Make failed automations report themselves instead of silently stopping.

- **Input — Each Recipe:** the current, dated version from Marina Dental, not last month's copy.
- **Input — Expected cadence:** weekdays at 08:30, silent at weekends.
- **Input — Failure message format:** short bullet list, plain language, no jargon, decisions first.

Run: Poke works the method in order — ask for a heartbeat or last-run line in digests; then define 'silent for too long' per Recipe; then require error text, not 'something went wrong'. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): failures you learn about the same day. In this scenario that arrives as a one-line status per automation: last run, next run, consumption against budget, dated and checkable against the source in under a minute.

Boundary in play: a watch that died quietly is worse than no watch. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Allowance or credits are consumed by background work, leaving nothing for interactive tasks. **Recovery:** budget background work separately and review consumption weekly against the cap; in recipe failure alerts specifically, compare the result with the evidence expected (failures you learn about the same day) and treat any mismatch as this failure.
- **Failure:** A trigger fires on look-alike events and produces noise until the user stops reading the alerts. **Recovery:** tighten the trigger wording with a negative example, and audit the first week of firings before trusting it; here that means pausing recipe failure alerts and confirming each recipe with the owner before continuing.
- **Failure:** An automation keeps running through holidays, travel or a changed situation because nobody paused it. **Recovery:** set pause dates and a resume checklist when the automation is created, not when it misfires; in recipe failure alerts specifically, compare the result with the evidence expected (failures you learn about the same day) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: failures you learn about the same day.
- [ ] Inputs actually used were the ones named (Each Recipe; expected cadence; failure message format) — nothing extra was pulled in.
- [ ] Review the last several firings and confirm each was a true positive worth acting on (for recipe failure alerts, against each recipe).
- [ ] Confirm the pause/resume control works by testing it once before you need it (for recipe failure alerts, against each recipe).
- [ ] Boundary held: a watch that died quietly is worse than no watch.
- [ ] Uncertain, skipped or guessed items in recipe failure alerts are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Automations that send, spend or book carry the same approval gates as interactive work — background does not mean unsupervised — in recipe failure alerts this protects failures you learn about the same day.
- Trigger scope is the narrowest that catches the real event; broad watches over private accounts need explicit justification.
- Every automation has a named owner, a pause method and a review date; orphaned automations get switched off.
- Skill-specific boundary for recipe failure alerts: a watch that died quietly is worse than no watch.

## Capability grounding and NOT VERIFIED

Grounding: [Poke capabilities](../../capabilities.md) documents reminders and scheduled/background automations (Recipes); [Poke safety and privacy](../../safety-and-privacy.md) sets this boundary: approval gates — spending, sending in your name, booking/cancelling and changing account settings require your explicit yes. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: free/Pro allowances are not published as exact numeric quotas, and after the allowance Poke continues in a lighter/slower mode. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

[Category index](../README.md) | [Poke overview](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.
