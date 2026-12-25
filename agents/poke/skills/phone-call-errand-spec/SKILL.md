---
name: phone-call-errand-spec
description: "Phone Call Errand Spec skill."
---

# Poke — Phone Call Errand Spec

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../../README.md](../../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Script a call errand: who to call, exact questions, answers to capture, lines not to cross.

## When to use it

Use this skill when: script a call errand: who to call, exact questions, answers to capture, lines not to cross.

## Inputs to give Poke

Number, questions, acceptable commitments

## Method

1. List questions in priority order.
2. Ban commitments: no purchases, no contracts.
3. Ask for verbatim answers on prices/dates.
4. Require a call summary with who they spoke to.

## Guardrail

Never delegate calls that need your identity verification or codes.

## Done when

Call outcomes you can trust and verify.

## Copy-ready starter

```text
Help me with: phone call errand spec. Inputs: Number, questions, acceptable commitments. Ask me before spending, sending, or booking anything. Report back with: call outcomes you can trust and verify.
```

## Worked example

Illustrative scenario (invented details): a restaurant that only takes phone reservations, needed for a table of six on Friday. The job: Script a call errand: who to call, exact questions, answers to capture, lines not to cross.

- **Input — Number:** the narrow version covering Maya Chen's items only, widened later if it works.
- **Input — Questions:** the three questions listed in the brief, answered with quoted sources.
- **Input — Acceptable commitments:** the narrow version covering Lena Fischer's items only, widened later if it works.

Run: Poke works the method in order — list questions in priority order; then ban commitments: no purchases, no contracts; then ask for verbatim answers on prices/dates. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): call outcomes you can trust and verify. In this scenario that arrives as a written record of what was agreed with the third party and what it cost, dated and checkable against the source in under a minute.

Boundary in play: never delegate calls that need your identity verification or codes. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "List questions in priority order" goes wrong in that the commitment step goes ahead on stale terms — price, availability or approval has moved since the brief. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of phone call errand spec.
- **Failure:** Costs (credits, expenses, top-ups) exceed the estimate with no warning. **Recovery:** approve a cap, not an open tab, and require itemised expenses afterwards; for phone call errand spec, re-check number against the source before re-running.
- **Failure:** The errand is completed but on different terms than approved (time, price, substitution). **Recovery:** state acceptable substitutions and price ceilings in advance; anything outside them comes back for approval; for phone call errand spec, re-check number against the source before re-running.

## Verification checklist

- [ ] Evidence exists and matches the brief: call outcomes you can trust and verify.
- [ ] Inputs actually used were the ones named (Number; questions; acceptable commitments) — nothing extra was pulled in.
- [ ] Check the confirmation name, time and terms against what you approved (for phone call errand spec, against number).
- [ ] Reconcile itemised expenses against the cap, including credits and top-ups (for phone call errand spec, against number).
- [ ] Boundary held: never delegate calls that need your identity verification or codes.
- [ ] Uncertain, skipped or guessed items in phone call errand spec are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Payment itself stays with you where the documented boundary says so; the agent prepares the decision — in phone call errand spec this protects call outcomes you can trust and verify.
- Spending and booking through a human helper carry the same approval gates and ceilings as any purchase.
- Only the minimum personal details are shared with third parties, named in advance.
- Skill-specific boundary for phone call errand spec: never delegate calls that need your identity verification or codes.

## Capability grounding and NOT VERIFIED

Documented basis: Poke Human on Ultra — real people help with reservations, calls, orders and rides, expenses charged against credits/at cost per secondary summaries (see [Poke capabilities](../../capabilities.md)), bounded by this rule in [Poke safety and privacy](../../safety-and-privacy.md): money ceilings — plan price, credits, top-ups and purchases count toward one monthly ceiling you set.

NOT VERIFIED: Ultra human-task expenses and top-ups can add cost beyond the plan price; current terms need confirming in your account. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

[Category index](../README.md) | [Poke overview](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.
