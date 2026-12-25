---
name: human-errand-briefing
description: "Human Errand Briefing skill."
---

# Poke — Human Errand Briefing

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../../README.md](../../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Brief a Poke Human errand on Ultra so a real person can execute without guessing your intent.

## When to use it

Use this skill when: brief a Poke Human errand on Ultra so a real person can execute without guessing your intent.

## Inputs to give Poke

Errand goal, constraints, budget, evidence wanted

## Method

1. Write for a stranger: no shared context assumed.
2. State budget including fees and tips.
3. Name acceptable substitutions.
4. Require confirmation evidence back.

## Guardrail

Human help is an Ultra feature per existing reference; exact task scope and staffing are NOT VERIFIED.

## Done when

Errands completed as briefed, with proof.

## Copy-ready starter

```text
Help me with: human errand briefing. Inputs: Errand goal, constraints, budget, evidence wanted. Ask me before spending, sending, or booking anything. Report back with: errands completed as briefed, with proof.
```

## Worked example

Illustrative scenario (invented details): a restaurant that only takes phone reservations, needed for a table of six on Friday. The job: Brief a Poke Human errand on Ultra so a real person can execute without guessing your intent.

- **Input — Errand goal:** the outcome stated in one sentence at the top of the brief.
- **Input — Constraints:** the narrow version covering Priya Nair's items only, widened later if it works.
- **Input — Budget:** $300 for the month, with $86 already used.
- **Input — Evidence wanted:** confirmation number plus a screenshot/link that can be checked in under a minute.

Run: Poke works the method in order — write for a stranger: no shared context assumed; then state budget including fees and tips; then name acceptable substitutions. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): errands completed as briefed, with proof. In this scenario that arrives as the confirmation name/number and exact terms, plus itemised expenses against the cap, dated and checkable against the source in under a minute.

Boundary in play: human help is an Ultra feature per existing reference; exact task scope and staffing are NOT VERIFIED. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Write for a stranger: no shared context assumed" goes wrong in that the drafting step produces fluent text with one wrong fact (name, date, amount) that reads as authoritative. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of human errand briefing.
- **Failure:** Personal details are shared with the third party beyond what the errand needs. **Recovery:** specify exactly what may be shared (name, party size, phone) and what may not; for human errand briefing, re-check errand goal against the source before re-running.
- **Failure:** The errand is completed but on different terms than approved (time, price, substitution). **Recovery:** state acceptable substitutions and price ceilings in advance; anything outside them comes back for approval; in human errand briefing specifically, compare the result with the evidence expected (errands completed as briefed, with proof) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: errands completed as briefed, with proof.
- [ ] Inputs actually used were the ones named (Errand goal; constraints; budget) — nothing extra was pulled in.
- [ ] Check the confirmation name, time and terms against what you approved (for human errand briefing, against errand goal).
- [ ] Confirm nothing beyond the agreed details was shared with the third party (for human errand briefing, against errand goal).
- [ ] Boundary held: human help is an Ultra feature per existing reference; exact task scope and staffing are NOT VERIFIED.
- [ ] Uncertain, skipped or guessed items in human errand briefing are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Spending and booking through a human helper carry the same approval gates and ceilings as any purchase — in human errand briefing this protects errands completed as briefed, with proof.
- Payment itself stays with you where the documented boundary says so; the agent prepares the decision.
- Only the minimum personal details are shared with third parties, named in advance.
- Skill-specific boundary for human errand briefing: human help is an Ultra feature per existing reference; exact task scope and staffing are NOT VERIFIED.

## Capability grounding and NOT VERIFIED

Documented basis: Poke Human on Ultra — real people help with reservations, calls, orders and rides, expenses charged against credits/at cost per secondary summaries (see [Poke capabilities](../../capabilities.md)), bounded by this rule in [Poke safety and privacy](../../safety-and-privacy.md): money ceilings — plan price, credits, top-ups and purchases count toward one monthly ceiling you set.

NOT VERIFIED: Ultra human-task expenses and top-ups can add cost beyond the plan price; current terms need confirming in your account. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

[Category index](../README.md) | [Poke overview](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.
