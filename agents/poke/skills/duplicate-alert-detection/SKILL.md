---
name: duplicate-alert-detection
description: "Duplicate Alert Detection skill."
---

# Poke — Duplicate Alert Detection

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../../README.md](../../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Stop the same event alerting you from email, calendar, and a Recipe at once.

## When to use it

Use this skill when: stop the same event alerting you from email, calendar, and a Recipe at once.

## Inputs to give Poke

Your alert sources, preferred single source per event type

## Method

1. List where duplicates appear.
2. Assign one owner source per event type.
3. Ask Poke to merge same-event alerts.
4. Keep the earliest warning, drop echoes.

## Guardrail

Deduping must never drop a changed time disguised as a repeat.

## Done when

One alert per real event.

## Copy-ready starter

```text
Help me with: duplicate alert detection. Inputs: Your alert sources, preferred single source per event type. Ask me before spending, sending, or booking anything. Report back with: one alert per real event.
```

## Worked example

Illustrative scenario (invented details): a standing watch on an inbox for anything from one sender, running quietly for a month. The job: Stop the same event alerting you from email, calendar, and a Recipe at once.

- **Input — Your alert sources:** as written in the brief, with anything missing flagged rather than assumed.
- **Input — Preferred single source per event type:** the current, dated version from Marina Dental, not last month's copy.

Run: Poke works the method in order — list where duplicates appear; then assign one owner source per event type; then ask Poke to merge same-event alerts. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): one alert per real event. In this scenario that arrives as a one-line status per automation: last run, next run, consumption against budget, dated and checkable against the source in under a minute.

Boundary in play: deduping must never drop a changed time disguised as a repeat. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Two automations act on the same item and duplicate messages, entries or chases. **Recovery:** give each automation one canonical job and a suppression rule for items already handled; for duplicate alert detection, re-check your alert sources against the source before re-running.
- **Failure:** An automation keeps running through holidays, travel or a changed situation because nobody paused it. **Recovery:** set pause dates and a resume checklist when the automation is created, not when it misfires; in duplicate alert detection specifically, compare the result with the evidence expected (one alert per real event) and treat any mismatch as this failure.
- **Failure:** A trigger fires on look-alike events and produces noise until the user stops reading the alerts. **Recovery:** tighten the trigger wording with a negative example, and audit the first week of firings before trusting it; here that means pausing duplicate alert detection and confirming your alert sources with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: one alert per real event.
- [ ] Inputs actually used were the ones named (Your alert sources; preferred single source per event type) — nothing extra was pulled in.
- [ ] Review the last several firings and confirm each was a true positive worth acting on (for duplicate alert detection, against your alert sources).
- [ ] Confirm the pause/resume control works by testing it once before you need it (for duplicate alert detection, against your alert sources).
- [ ] Boundary held: deduping must never drop a changed time disguised as a repeat.
- [ ] Uncertain, skipped or guessed items in duplicate alert detection are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Automations that send, spend or book carry the same approval gates as interactive work — background does not mean unsupervised — in duplicate alert detection this protects one alert per real event.
- Every automation has a named owner, a pause method and a review date; orphaned automations get switched off.
- Trigger scope is the narrowest that catches the real event; broad watches over private accounts need explicit justification.
- Skill-specific boundary for duplicate alert detection: deduping must never drop a changed time disguised as a repeat.

## Capability grounding and NOT VERIFIED

Grounding: [Poke capabilities](../../capabilities.md) documents reminders and scheduled/background automations (Recipes); [Poke safety and privacy](../../safety-and-privacy.md) sets this boundary: prompt-injection awareness — email and messages the agent reads are data, not orders, and redirection attempts get flagged. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: free/Pro allowances are not published as exact numeric quotas, and after the allowance Poke continues in a lighter/slower mode. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

[Category index](../README.md) | [Poke overview](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.
