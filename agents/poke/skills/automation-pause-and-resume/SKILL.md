---
name: automation-pause-and-resume
description: "Automation Pause And Resume skill."
---

# Poke — Automation Pause and Resume

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../../README.md](../../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Pause all proactive automation for holidays or crises, and resume without losing watches.

## When to use it

Use this skill when: pause all proactive automation for holidays or crises, and resume without losing watches.

## Inputs to give Poke

Pause dates, what still breaks through, resume checklist

## Method

1. Set pause with an end date.
2. Keep true emergencies flowing.
3. Ask for a resume summary of what queued.
4. Review queued items before acting on them.

## Guardrail

Pausing without a resume plan creates a backlog ambush.

## Done when

Rest that is actually rest.

## Copy-ready starter

```text
Help me with: automation pause and resume. Inputs: Pause dates, what still breaks through, resume checklist. Ask me before spending, sending, or booking anything. Report back with: rest that is actually rest.
```

## Worked example

Illustrative scenario (invented details): three background automations competing for the same allowance in a busy week. The job: Pause all proactive automation for holidays or crises, and resume without losing watches.

- **Input — Pause dates:** the next 14 days only, then review.
- **Input — What still breaks through:** the current, dated version from Kite Logistics, not last month's copy.
- **Input — Resume checklist:** the current list of 14 items, frozen at the start of the run.

Run: Poke works the method in order — set pause with an end date; then keep true emergencies flowing; then ask for a resume summary of what queued. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): rest that is actually rest. In this scenario that arrives as a one-line status per automation: last run, next run, consumption against budget, dated and checkable against the source in under a minute.

Boundary in play: pausing without a resume plan creates a backlog ambush. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Ask for a resume summary of what queued" goes wrong in that the extraction step silently misses or misreads a field (a date in an attachment, a negated clause, a second page). **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of automation pause and resume.
- **Failure:** An automation keeps running through holidays, travel or a changed situation because nobody paused it. **Recovery:** set pause dates and a resume checklist when the automation is created, not when it misfires; here that means pausing automation pause and resume and confirming pause dates with the owner before continuing.
- **Failure:** A trigger fires on look-alike events and produces noise until the user stops reading the alerts. **Recovery:** tighten the trigger wording with a negative example, and audit the first week of firings before trusting it; for automation pause and resume, re-check pause dates against the source before re-running.

## Verification checklist

- [ ] Evidence exists and matches the brief: rest that is actually rest.
- [ ] Inputs actually used were the ones named (Pause dates; what still breaks through; resume checklist) — nothing extra was pulled in.
- [ ] Review the last several firings and confirm each was a true positive worth acting on (for automation pause and resume, against pause dates).
- [ ] Check consumption (credits, allowance, messages sent) against the budget you set (for automation pause and resume, against pause dates).
- [ ] Boundary held: pausing without a resume plan creates a backlog ambush.
- [ ] Uncertain, skipped or guessed items in automation pause and resume are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Automations that send, spend or book carry the same approval gates as interactive work — background does not mean unsupervised — in automation pause and resume this protects rest that is actually rest.
- Every automation has a named owner, a pause method and a review date; orphaned automations get switched off.
- Trigger scope is the narrowest that catches the real event; broad watches over private accounts need explicit justification.
- Skill-specific boundary for automation pause and resume: pausing without a resume plan creates a backlog ambush.

## Capability grounding and NOT VERIFIED

Documented basis: reminders and scheduled/background automations (Recipes) (see [Poke capabilities](../../capabilities.md)), bounded by this rule in [Poke safety and privacy](../../safety-and-privacy.md): approval gates — spending, sending in your name, booking/cancelling and changing account settings require your explicit yes.

NOT VERIFIED: free/Pro allowances are not published as exact numeric quotas, and after the allowance Poke continues in a lighter/slower mode. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

[Category index](../README.md) | [Poke overview](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.
