---
name: recipe-scope-writing
description: "Recipe Scope Writing skill."
---

# Poke — Recipe Scope Writing

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../../README.md](../../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Write Recipe scopes narrow enough to be safe: one job, named inputs, named output, stop rule.

## When to use it

Use this skill when: write Recipe scopes narrow enough to be safe: one job, named inputs, named output, stop rule.

## Inputs to give Poke

Job, inputs, output channel, stop rule

## Method

1. One Recipe, one job.
2. Name exact accounts it may read.
3. Name the single output: alert, digest, or draft.
4. Add failure behaviour: report, never improvise.

## Guardrail

Scope creep inside a Recipe is how quiet automations go wrong.

## Done when

Recipes you can explain in one sentence.

## Copy-ready starter

```text
Help me with: recipe scope writing. Inputs: Job, inputs, output channel, stop rule. Ask me before spending, sending, or booking anything. Report back with: recipes you can explain in one sentence.
```

## Worked example

Illustrative scenario (invented details): a standing watch on an inbox for anything from one sender, running quietly for a month. The job: Write Recipe scopes narrow enough to be safe: one job, named inputs, named output, stop rule.

- **Input — Job:** as written in the brief, with anything missing flagged rather than assumed.
- **Input — Inputs:** as written in the brief, with anything missing flagged rather than assumed (for inputs specifically, re-checked at run time).
- **Input — Output channel:** the existing thread with the named participants; no new group created.
- **Input — Stop rule:** the written rules in the brief; anything ambiguous is queued, not guessed.

Run: Poke works the method in order — one Recipe, one job; then name exact accounts it may read; then name the single output: alert, digest, or draft. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): recipes you can explain in one sentence. In this scenario that arrives as a firing log for the first week: trigger, item, action taken, true or false positive, dated and checkable against the source in under a minute.

Boundary in play: scope creep inside a Recipe is how quiet automations go wrong. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Name exact accounts it may read" goes wrong in that the extraction step silently misses or misreads a field (a date in an attachment, a negated clause, a second page). **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of recipe scope writing.
- **Failure:** Allowance or credits are consumed by background work, leaving nothing for interactive tasks. **Recovery:** budget background work separately and review consumption weekly against the cap; here that means pausing recipe scope writing and confirming job with the owner before continuing.
- **Failure:** Two automations act on the same item and duplicate messages, entries or chases. **Recovery:** give each automation one canonical job and a suppression rule for items already handled; for recipe scope writing, re-check job against the source before re-running.

## Verification checklist

- [ ] Evidence exists and matches the brief: recipes you can explain in one sentence.
- [ ] Inputs actually used were the ones named (Job; inputs; output channel) — nothing extra was pulled in.
- [ ] Check consumption (credits, allowance, messages sent) against the budget you set (for recipe scope writing, against job).
- [ ] Confirm the pause/resume control works by testing it once before you need it (for recipe scope writing, against job).
- [ ] Boundary held: scope creep inside a Recipe is how quiet automations go wrong.
- [ ] Uncertain, skipped or guessed items in recipe scope writing are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Automations that send, spend or book carry the same approval gates as interactive work — background does not mean unsupervised — in recipe scope writing this protects recipes you can explain in one sentence.
- Every automation has a named owner, a pause method and a review date; orphaned automations get switched off.
- Trigger scope is the narrowest that catches the real event; broad watches over private accounts need explicit justification.
- Skill-specific boundary for recipe scope writing: scope creep inside a Recipe is how quiet automations go wrong.

## Capability grounding and NOT VERIFIED

Grounding: [Poke capabilities](../../capabilities.md) documents reminders and scheduled/background automations (Recipes); [Poke safety and privacy](../../safety-and-privacy.md) sets this boundary: least privilege — read-only before write, one account at a time, narrow scopes, revoke what you stop using. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: free/Pro allowances are not published as exact numeric quotas, and after the allowance Poke continues in a lighter/slower mode. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

[Category index](../README.md) | [Poke overview](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.
