---
name: watch-only-reporting
description: "Watch Only Reporting skill."
---

# Poke — Watch-Only Reporting

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../../README.md](../../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Use Poke purely as a watcher that reports change and recommends, while you execute.

## When to use it

Use this skill when: use Poke purely as a watcher that reports change and recommends, while you execute.

## Inputs to give Poke

Thing watched, change definition, recommendation format

## Method

1. State 'watch and report only' explicitly.
2. Define material change with examples.
3. Ask for a recommendation with each report.
4. Keep execution in your hands.

## Guardrail

Watch-only is the safest first mode for anything involving money.

## Done when

Awareness without delegated execution.

## Copy-ready starter

```text
Help me with: watch-only reporting. Inputs: Thing watched, change definition, recommendation format. Ask me before spending, sending, or booking anything. Report back with: awareness without delegated execution.
```

## Worked example

Illustrative scenario (invented details): a standing watch on an inbox for anything from one sender, running quietly for a month. The job: Use Poke purely as a watcher that reports change and recommends, while you execute.

- **Input — Thing watched:** as written in the brief, with anything missing flagged rather than assumed.
- **Input — Change definition:** the narrow version covering Sam Okafor's items only, widened later if it works.
- **Input — Recommendation format:** short bullet list, plain language, no jargon, decisions first.

Run: Poke works the method in order — state 'watch and report only' explicitly; then define material change with examples; then ask for a recommendation with each report. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): awareness without delegated execution. In this scenario that arrives as a firing log for the first week: trigger, item, action taken, true or false positive, dated and checkable against the source in under a minute.

Boundary in play: watch-only is the safest first mode for anything involving money. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "State 'watch and report only' explicitly" goes wrong in that the watching step goes quiet — the trigger, account or allowance failed silently and absence of alerts reads as 'all clear'. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of watch-only reporting.
- **Failure:** Allowance or credits are consumed by background work, leaving nothing for interactive tasks. **Recovery:** budget background work separately and review consumption weekly against the cap; here that means pausing watch-only reporting and confirming thing watched with the owner before continuing.
- **Failure:** Two automations act on the same item and duplicate messages, entries or chases. **Recovery:** give each automation one canonical job and a suppression rule for items already handled; in watch-only reporting specifically, compare the result with the evidence expected (awareness without delegated execution) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: awareness without delegated execution.
- [ ] Inputs actually used were the ones named (Thing watched; change definition; recommendation format) — nothing extra was pulled in.
- [ ] Check consumption (credits, allowance, messages sent) against the budget you set (for watch-only reporting, against thing watched).
- [ ] Review the last several firings and confirm each was a true positive worth acting on (for watch-only reporting, against thing watched).
- [ ] Boundary held: watch-only is the safest first mode for anything involving money.
- [ ] Uncertain, skipped or guessed items in watch-only reporting are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Trigger scope is the narrowest that catches the real event; broad watches over private accounts need explicit justification — in watch-only reporting this protects awareness without delegated execution.
- Every automation has a named owner, a pause method and a review date; orphaned automations get switched off.
- Automations that send, spend or book carry the same approval gates as interactive work — background does not mean unsupervised.
- Skill-specific boundary for watch-only reporting: watch-only is the safest first mode for anything involving money.

## Capability grounding and NOT VERIFIED

Documented basis: reminders and scheduled/background automations (Recipes) (see [Poke capabilities](../../capabilities.md)), bounded by this rule in [Poke safety and privacy](../../safety-and-privacy.md): approval gates — spending, sending in your name, booking/cancelling and changing account settings require your explicit yes.

NOT VERIFIED: free/Pro allowances are not published as exact numeric quotas, and after the allowance Poke continues in a lighter/slower mode. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

[Category index](../README.md) | [Poke overview](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.
