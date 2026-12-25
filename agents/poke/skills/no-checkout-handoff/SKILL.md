---
name: no-checkout-handoff
description: "No Checkout Handoff skill."
---

# Poke — No-Checkout Handoff

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../../README.md](../../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Use Poke to prepare a purchase decision, then complete checkout yourself; Poke does not browse or check out in this boundary.

## When to use it

Use this skill when: use Poke to prepare a purchase decision, then complete checkout yourself; Poke does not browse or check out in this boundary.

## Inputs to give Poke

Product criteria, budget, evidence needed to decide

## Method

1. Ask for options summary from mail/calendar context you provide.
2. Verify prices yourself at the merchant.
3. Complete payment in your own browser/app.
4. Forward confirmation mail for filing.

## Guardrail

Do not paste card numbers or one-time codes into chat, ever.

## Done when

Buying decisions prepared, payment kept yours.

## Copy-ready starter

```text
Help me with: no-checkout handoff. Inputs: Product criteria, budget, evidence needed to decide. Ask me before spending, sending, or booking anything. Report back with: buying decisions prepared, payment kept yours.
```

## Worked example

Illustrative scenario (invented details): a small studio closing its books on the last Friday of the month, with one disputed charge in the mix. The job: Use Poke to prepare a purchase decision, then complete checkout yourself; Poke does not browse or check out in this boundary.

- **Input — Product criteria:** the written rules in the brief; anything ambiguous is queued, not guessed.
- **Input — Budget:** a ceiling of $120 including fees and top-ups.
- **Input — Evidence needed to decide:** confirmation number plus a screenshot/link that can be checked in under a minute.

Run: Poke works the method in order — ask for options summary from mail/calendar context you provide; then verify prices yourself at the merchant; then complete payment in your own browser/app. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): buying decisions prepared, payment kept yours. In this scenario that arrives as a short table of charges/entries with duplicates and exceptions flagged separately, dated and checkable against the source in under a minute.

Boundary in play: do not paste card numbers or one-time codes into chat, ever. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Ask for options summary from mail/calendar context you provide" goes wrong in that the extraction step silently misses or misreads a field (a date in an attachment, a negated clause, a second page). **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of no-checkout handoff.
- **Failure:** A price, credit balance or ceiling quoted earlier has changed by the time the action runs. **Recovery:** re-read the current figure at action time and re-approve if it moved beyond the agreed tolerance; in no-checkout handoff specifically, compare the result with the evidence expected (buying decisions prepared, payment kept yours) and treat any mismatch as this failure.
- **Failure:** A duplicate of an already-recorded charge is entered again under a slightly different description. **Recovery:** search by amount plus date before creating anything new; if a near-match exists, link to it and ask; here that means pausing no-checkout handoff and confirming product criteria with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: buying decisions prepared, payment kept yours.
- [ ] Inputs actually used were the ones named (Product criteria; budget; evidence needed to decide) — nothing extra was pulled in.
- [ ] Check the final balance or remaining credit against the ceiling you set, not against the agent's summary (for no-checkout handoff, against product criteria).
- [ ] Recompute at least one total by hand from its line items and compare it with the figure reported (for no-checkout handoff, against product criteria).
- [ ] Boundary held: do not paste card numbers or one-time codes into chat, ever.
- [ ] Uncertain, skipped or guessed items in no-checkout handoff are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Money movement stays approval-gated with the exact amount, recipient and account shown; a vague 'go ahead' from earlier in the thread does not cover a new amount — in no-checkout handoff this protects buying decisions prepared, payment kept yours.
- One ceiling counts everything — plan price, credits, top-ups and the purchase itself — so small charges cannot leak past the limit unnoticed.
- Drafts and proposals are the default output; paying, marking paid or confirming a purchase is a separate, explicitly approved step.
- Skill-specific boundary for no-checkout handoff: do not paste card numbers or one-time codes into chat, ever.

## Capability grounding and NOT VERIFIED

Documented basis: Poke Human on Ultra — real people help with reservations, calls, orders and rides, expenses charged against credits/at cost per secondary summaries (see [Poke capabilities](../../capabilities.md)), bounded by this rule in [Poke safety and privacy](../../safety-and-privacy.md): money ceilings — plan price, credits, top-ups and purchases count toward one monthly ceiling you set.

NOT VERIFIED: Ultra human-task expenses and top-ups can add cost beyond the plan price; current terms need confirming in your account. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

[Category index](../README.md) | [Poke overview](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.
