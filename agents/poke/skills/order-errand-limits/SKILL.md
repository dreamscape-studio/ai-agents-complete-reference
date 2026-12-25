---
name: order-errand-limits
description: "Order Errand Limits skill."
---

# Poke — Order Errand Limits

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../../README.md](../../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Bound an order errand with item specs, substitution rules, and a hard total.

## When to use it

Use this skill when: bound an order errand with item specs, substitution rules, and a hard total.

## Inputs to give Poke

Items, brands or equivalents, total cap, delivery window

## Method

1. Specify must-match vs flexible items.
2. Cap the total including delivery and tip.
3. Define substitution authority per item.
4. Require itemised receipt evidence.

## Guardrail

Poke itself does not check out in this reference's boundary; human order errands on Ultra are documented in general terms, details NOT VERIFIED.

## Done when

Orders that match the list and the cap.

## Copy-ready starter

```text
Help me with: order errand limits. Inputs: Items, brands or equivalents, total cap, delivery window. Ask me before spending, sending, or booking anything. Report back with: orders that match the list and the cap.
```

## Worked example

Illustrative scenario (invented details): a supplier order that must go out before a price rise takes effect on Monday. The job: Bound an order errand with item specs, substitution rules, and a hard total.

- **Input — Items:** the narrow version covering Omar Haddad's items only, widened later if it works.
- **Input — Brands or equivalents:** as written in the brief, with anything missing flagged rather than assumed.
- **Input — Total cap:** a cap of $45, itemised afterwards.
- **Input — Delivery window:** every Monday 09:00, plus a manual run on request.

Run: Poke works the method in order — specify must-match vs flexible items; then cap the total including delivery and tip; then define substitution authority per item. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): orders that match the list and the cap. In this scenario that arrives as a reconciliation between systems with every difference explained by name, dated and checkable against the source in under a minute.

Boundary in play: poke itself does not check out in this reference's boundary; human order errands on Ultra are documented in general terms, details NOT VERIFIED. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Specify must-match vs flexible items" goes wrong in that the checking step compares against the agent's own summary instead of the source, so an early error validates itself. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of order errand limits.
- **Failure:** An exception (damaged, returned, short-shipped) is forced into the normal flow and corrupts the records. **Recovery:** queue exceptions with photos/evidence for a human decision instead of normalising them away; here that means pausing order errand limits and confirming items with the owner before continuing.
- **Failure:** A listing edit introduces a wrong price, variant or claim that customers then rely on. **Recovery:** preview listing changes as a diff and approve price/claim changes explicitly before publishing; in order errand limits specifically, compare the result with the evidence expected (orders that match the list and the cap) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: orders that match the list and the cap.
- [ ] Inputs actually used were the ones named (Items; brands or equivalents; total cap) — nothing extra was pulled in.
- [ ] Reconcile counts/totals between the systems involved and explain every difference (for order errand limits, against items).
- [ ] Confirm exception items are queued with evidence, not silently closed (for order errand limits, against items).
- [ ] Boundary held: poke itself does not check out in this reference's boundary; human order errands on Ultra are documented in general terms, details NOT VERIFIED.
- [ ] Uncertain, skipped or guessed items in order errand limits are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Customer personal data from orders stays in the order system; it is not copied into chats or spreadsheets unnecessarily — in order errand limits this protects orders that match the list and the cap.
- Orders, payments and published listing changes are approval-gated with totals and destinations shown.
- Supplier bank-detail changes are treated as a fraud signal until verified through a known channel.
- Skill-specific boundary for order errand limits: poke itself does not check out in this reference's boundary; human order errands on Ultra are documented in general terms, details NOT VERIFIED.

## Capability grounding and NOT VERIFIED

Documented basis: Poke Human on Ultra — real people help with reservations, calls, orders and rides, expenses charged against credits/at cost per secondary summaries (see [Poke capabilities](../../capabilities.md)), bounded by this rule in [Poke safety and privacy](../../safety-and-privacy.md): money ceilings — plan price, credits, top-ups and purchases count toward one monthly ceiling you set.

NOT VERIFIED: Ultra human-task expenses and top-ups can add cost beyond the plan price; current terms need confirming in your account. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

[Category index](../README.md) | [Poke overview](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.
