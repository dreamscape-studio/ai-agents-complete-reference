---
name: ultra-credit-tracking
description: "Ultra Credit Tracking skill."
---

# Poke — Ultra Credit Tracking

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../../README.md](../../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Track Ultra credit burn weekly so human errands and automations do not exhaust the month early.

## When to use it

Use this skill when: track Ultra credit burn weekly so human errands and automations do not exhaust the month early.

## Inputs to give Poke

Credit balance, burn by category, days left

## Method

1. Log credits per errand and automation.
2. Project month-end at current burn.
3. Set a reserve for emergencies.
4. Decide top-up vs defer before hitting zero.

## Guardrail

1 credit = $1 of usage per the dated pricing snapshot; verify before relying.

## Done when

Credits spent on purpose, not by drift.

## Copy-ready starter

```text
Help me with: ultra credit tracking. Inputs: Credit balance, burn by category, days left. Ask me before spending, sending, or booking anything. Report back with: credits spent on purpose, not by drift.
```

## Worked example

Illustrative scenario (invented details): a small studio closing its books on the last Friday of the month, with one disputed charge in the mix. The job: Track Ultra credit burn weekly so human errands and automations do not exhaust the month early.

- **Input — Credit balance:** 212 credits remaining this month, checked today.
- **Input — Burn by category:** the current, dated version from Alder & Co., not last month's copy.
- **Input — Days left:** the narrow version covering Sam Okafor's items only, widened later if it works.

Run: Poke works the method in order — log credits per errand and automation; then project month-end at current burn; then set a reserve for emergencies. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): credits spent on purpose, not by drift. In this scenario that arrives as a short table of charges/entries with duplicates and exceptions flagged separately, dated and checkable against the source in under a minute.

Boundary in play: 1 credit = $1 of usage per the dated pricing snapshot; verify before relying. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** A payment destination or bank detail differs from the one on file. **Recovery:** treat any changed destination as a fraud signal: verify through a channel you already trust, never the message that announced the change; in ultra credit tracking specifically, compare the result with the evidence expected (credits spent on purpose, not by drift) and treat any mismatch as this failure.
- **Failure:** A duplicate of an already-recorded charge is entered again under a slightly different description. **Recovery:** search by amount plus date before creating anything new; if a near-match exists, link to it and ask; in ultra credit tracking specifically, compare the result with the evidence expected (credits spent on purpose, not by drift) and treat any mismatch as this failure.
- **Failure:** A price, credit balance or ceiling quoted earlier has changed by the time the action runs. **Recovery:** re-read the current figure at action time and re-approve if it moved beyond the agreed tolerance; for ultra credit tracking, re-check credit balance against the source before re-running.

## Verification checklist

- [ ] Evidence exists and matches the brief: credits spent on purpose, not by drift.
- [ ] Inputs actually used were the ones named (Credit balance; burn by category; days left) — nothing extra was pulled in.
- [ ] Recompute at least one total by hand from its line items and compare it with the figure reported (for ultra credit tracking, against credit balance).
- [ ] Confirm no duplicate exists by searching the ledger/account for the same amount within seven days (for ultra credit tracking, against credit balance).
- [ ] Boundary held: 1 credit = $1 of usage per the dated pricing snapshot; verify before relying.
- [ ] Uncertain, skipped or guessed items in ultra credit tracking are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Money movement stays approval-gated with the exact amount, recipient and account shown; a vague 'go ahead' from earlier in the thread does not cover a new amount — in ultra credit tracking this protects credits spent on purpose, not by drift.
- Drafts and proposals are the default output; paying, marking paid or confirming a purchase is a separate, explicitly approved step.
- One ceiling counts everything — plan price, credits, top-ups and the purchase itself — so small charges cannot leak past the limit unnoticed.
- Skill-specific boundary for ultra credit tracking: 1 credit = $1 of usage per the dated pricing snapshot; verify before relying.

## Capability grounding and NOT VERIFIED

Grounding: [Poke capabilities](../../capabilities.md) documents Poke Human on Ultra — real people help with reservations, calls, orders and rides, expenses charged against credits/at cost per secondary summaries; [Poke safety and privacy](../../safety-and-privacy.md) sets this boundary: money ceilings — plan price, credits, top-ups and purchases count toward one monthly ceiling you set. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: Ultra human-task expenses and top-ups can add cost beyond the plan price; current terms need confirming in your account. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

[Category index](../README.md) | [Poke overview](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.
