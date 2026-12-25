---
name: proactive-trigger-design
description: "Proactive Trigger Design skill."
---

# Poke — Proactive Trigger Design

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../../README.md](../../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Design triggers that fire on meaningful change, not on any activity in a connected account.

## When to use it

Use this skill when: design triggers that fire on meaningful change, not on any activity in a connected account.

## Inputs to give Poke

Event worth interrupting for, threshold, expiry

## Method

1. Write the trigger as 'message me when X crosses Y'.
2. Add a cooldown so it cannot repeat hourly.
3. Set an expiry or review date.
4. Test against last week's data mentally.

## Guardrail

If you cannot state the threshold, you want a digest, not an alert.

## Done when

Proactive messages you are glad to receive.

## Copy-ready starter

```text
Help me with: proactive trigger design. Inputs: Event worth interrupting for, threshold, expiry. Ask me before spending, sending, or booking anything. Report back with: proactive messages you are glad to receive.
```

## Worked example

Illustrative scenario (invented details): a standing watch on an inbox for anything from one sender, running quietly for a month. The job: Design triggers that fire on meaningful change, not on any activity in a connected account.

- **Input — Event worth interrupting for, threshold, expiry:** expires after 30 days unless explicitly renewed.

Run: Poke works the method in order — write the trigger as 'message me when X crosses Y'; then add a cooldown so it cannot repeat hourly; then set an expiry or review date. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): proactive messages you are glad to receive. In this scenario that arrives as a firing log for the first week: trigger, item, action taken, true or false positive, dated and checkable against the source in under a minute.

Boundary in play: if you cannot state the threshold, you want a digest, not an alert. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Write the trigger as 'message me when X crosses Y'" goes wrong in that the message/reminder step fires at the wrong time, to the wrong audience, or after the situation has already changed. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of proactive trigger design.
- **Failure:** Allowance or credits are consumed by background work, leaving nothing for interactive tasks. **Recovery:** budget background work separately and review consumption weekly against the cap; for proactive trigger design, re-check event worth interrupting for, threshold, expiry against the source before re-running.
- **Failure:** An automation keeps running through holidays, travel or a changed situation because nobody paused it. **Recovery:** set pause dates and a resume checklist when the automation is created, not when it misfires; in proactive trigger design specifically, compare the result with the evidence expected (proactive messages you are glad to receive) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: proactive messages you are glad to receive.
- [ ] Inputs actually used were the ones named (Event worth interrupting for, threshold, expiry) — nothing extra was pulled in.
- [ ] Check consumption (credits, allowance, messages sent) against the budget you set (for proactive trigger design, against event worth interrupting for, threshold, expiry).
- [ ] Confirm the pause/resume control works by testing it once before you need it (for proactive trigger design, against event worth interrupting for, threshold, expiry).
- [ ] Boundary held: if you cannot state the threshold, you want a digest, not an alert.
- [ ] Uncertain, skipped or guessed items in proactive trigger design are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Automations that send, spend or book carry the same approval gates as interactive work — background does not mean unsupervised — in proactive trigger design this protects proactive messages you are glad to receive.
- Every automation has a named owner, a pause method and a review date; orphaned automations get switched off.
- Trigger scope is the narrowest that catches the real event; broad watches over private accounts need explicit justification.
- Skill-specific boundary for proactive trigger design: if you cannot state the threshold, you want a digest, not an alert.

## Capability grounding and NOT VERIFIED

This skill relies on reminders and scheduled/background automations (Recipes), as documented in [Poke capabilities](../../capabilities.md). The governing rule from [Poke safety and privacy](../../safety-and-privacy.md) is: least privilege — read-only before write, one account at a time, narrow scopes, revoke what you stop using.

NOT VERIFIED: free/Pro allowances are not published as exact numeric quotas, and after the allowance Poke continues in a lighter/slower mode. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

[Category index](../README.md) | [Poke overview](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.
