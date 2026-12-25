---
name: errand-cost-approval
description: "Errand Cost Approval skill."
---

# Poke — Errand Cost Approval

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../../README.md](../../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Approve errand costs in advance with credits, expenses, and top-ups counted in one ceiling.

## When to use it

Use this skill when: approve errand costs in advance with credits, expenses, and top-ups counted in one ceiling.

## Inputs to give Poke

Errand estimate, credit balance, monthly ceiling

## Method

1. Ask for estimate before the errand starts.
2. Approve a cap, not an open tab.
3. Require itemised expenses after.
4. Count top-ups in the same ceiling.

## Guardrail

Ultra credits reset monthly with no carry-over per pricing page snapshot; confirm current terms.

## Done when

No surprise errand bills.

## Copy-ready starter

```text
Help me with: errand cost approval. Inputs: Errand estimate, credit balance, monthly ceiling. Ask me before spending, sending, or booking anything. Report back with: no surprise errand bills.
```

## Worked example

Illustrative scenario (invented details): a small studio closing its books on the last Friday of the month, with one disputed charge in the mix. The job: Approve errand costs in advance with credits, expenses, and top-ups counted in one ceiling.

- **Input — Errand estimate:** an estimate of $38, approved up to a $45 cap.
- **Input — Credit balance:** 212 credits remaining this month, checked today.
- **Input — Monthly ceiling:** $300 for the month across plan, credits, top-ups and purchases.

Run: Poke works the method in order — ask for estimate before the errand starts; then approve a cap, not an open tab; then require itemised expenses after. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): no surprise errand bills. In this scenario that arrives as a short table of charges/entries with duplicates and exceptions flagged separately, dated and checkable against the source in under a minute.

Boundary in play: ultra credits reset monthly with no carry-over per pricing page snapshot; confirm current terms. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** A price, credit balance or ceiling quoted earlier has changed by the time the action runs. **Recovery:** re-read the current figure at action time and re-approve if it moved beyond the agreed tolerance; in errand cost approval specifically, compare the result with the evidence expected (no surprise errand bills) and treat any mismatch as this failure.
- **Failure:** A duplicate of an already-recorded charge is entered again under a slightly different description. **Recovery:** search by amount plus date before creating anything new; if a near-match exists, link to it and ask; in errand cost approval specifically, compare the result with the evidence expected (no surprise errand bills) and treat any mismatch as this failure.
- **Failure:** A payment destination or bank detail differs from the one on file. **Recovery:** treat any changed destination as a fraud signal: verify through a channel you already trust, never the message that announced the change; for errand cost approval, re-check errand estimate against the source before re-running.

## Verification checklist

- [ ] Evidence exists and matches the brief: no surprise errand bills.
- [ ] Inputs actually used were the ones named (Errand estimate; credit balance; monthly ceiling) — nothing extra was pulled in.
- [ ] Confirm no duplicate exists by searching the ledger/account for the same amount within seven days (for errand cost approval, against errand estimate).
- [ ] Recompute at least one total by hand from its line items and compare it with the figure reported (for errand cost approval, against errand estimate).
- [ ] Boundary held: ultra credits reset monthly with no carry-over per pricing page snapshot; confirm current terms.
- [ ] Uncertain, skipped or guessed items in errand cost approval are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Drafts and proposals are the default output; paying, marking paid or confirming a purchase is a separate, explicitly approved step — in errand cost approval this protects no surprise errand bills.
- One ceiling counts everything — plan price, credits, top-ups and the purchase itself — so small charges cannot leak past the limit unnoticed.
- Money movement stays approval-gated with the exact amount, recipient and account shown; a vague 'go ahead' from earlier in the thread does not cover a new amount.
- Skill-specific boundary for errand cost approval: ultra credits reset monthly with no carry-over per pricing page snapshot; confirm current terms.

## Capability grounding and NOT VERIFIED

This skill relies on Poke Human on Ultra — real people help with reservations, calls, orders and rides, expenses charged against credits/at cost per secondary summaries, as documented in [Poke capabilities](../../capabilities.md). The governing rule from [Poke safety and privacy](../../safety-and-privacy.md) is: money ceilings — plan price, credits, top-ups and purchases count toward one monthly ceiling you set.

NOT VERIFIED: Ultra human-task expenses and top-ups can add cost beyond the plan price; current terms need confirming in your account. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

[Category index](../README.md) | [Poke overview](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.
