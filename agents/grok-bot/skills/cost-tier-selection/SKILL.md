---
name: cost-tier-selection
description: Pick a tier from measured usage, not fear of running out.
---

# Choosing Premium, Super, or Ultra

[Grok Bot overview](../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Grok Bot or its maker. Official sources win on conflict. Unconfirmed items are marked NOT VERIFIED.

## Purpose

Pick a tier from measured usage, not fear of running out. This skill is written for Grok Bot specifically: named Bots working from one persistent shared cloud computer, with approval prompts (allow once, allow always, deny) and a shared weekly usage pool.

## Inputs to gather first

Current tier; pool exhaustion frequency; top-up spend

## Procedure

1. Start from documented prices: premium $30/month, super $100/month, ultra $200/month, annual options exist
2. Note free and plus do not include grok bot
3. Upgrade only after the pool blocks valuable work repeatedly
4. Compare top-up spend against the tier jump

## Approval and shared-computer notes

- Keep sending, spending, booking, deleting, and account changes behind allow once until a long clean record earns a narrow exception.
- Remember every personal Bot shares the same computer, files, and sign-ins; scope in words is not isolation in fact.
- Schedule heavy work with the shared weekly usage pool in mind, and keep headroom for urgent tasks.

## Evidence of done

Tier decision with usage evidence. Check it against the source app, file, or confirmation rather than trusting the Bot's summary alone.

## Worked example

Invented example, using this skill exactly as written — pick a tier from measured usage, not fear of running out:

- **Input:** current tier, pool exhaustion frequency, and top-up spend — concretely, a list covering Friday 12 June to the end of that month, including one item of $1266 from Mossfield School and one suspiciously round $522 entry with no receipt.
- **Run:** the run follows the steps above, beginning: start from documented prices: premium $30/month, super $100/month, ultra $200/month, annual options exist; the step that decides quality here is: upgrade only after the pool blocks valuable work repeatedly.
- **Output:** the finished result of choosing premium, super, or ultra, dealing with the input material item by item and naming the single item that could not be verified explicitly at the end.
- **Human gate:** Marcus Webb reads the output against the original input before anything is sent, shared, booked, or filed as final.

## Failure modes and recovery

- **Totals that do not reconcile.** Symptom: the headline total differs from the sum of the listed rows because a row was edited after the total was computed. Recovery: recompute from the rows, show the arithmetic, and never hand-adjust a total to match an expected figure.
- **Currency, tax, or period silently mixed.** Symptom: figures from two currencies, or gross and net amounts, are added together as if comparable. Recovery: label every figure with currency, tax basis, and period, and refuse to total across labels.
- **Skipping the step that does the checking.** Symptom: under time pressure the run jumps past "upgrade only after the pool blocks valuable work repeatedly" and produces output that looks finished. Recovery: treat that step as the gate it is: redo the run from that step, compare before and after, and only then accept the output.
- **Stale or wrong input: current tier.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Allow-always creep.** Symptom: a narrow approval is granted as 'allow always' for convenience and later covers a materially different action on the shared computer. Recovery: keep sending, spending, booking, deleting, and account changes on allow once; review standing approvals on a schedule and revoke any you cannot justify.

## Verification checklist

- [ ] Tier decision with usage evidence.
- [ ] Spot-check the largest figure and one random figure against the source document, not against the summary.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- No payment, purchase, top-up, or price commitment is made inside this skill; amounts above the ceiling you set stop the run for your explicit yes.
- Grok Bot boundary ([Safety and privacy](../../safety-and-privacy.md), "Rules that prevent most harm"): approval gates for sending, spending, booking, deleting, and account changes, remembering that separate Bots are not a security boundary because they share one computer.
- Least access for this job: the following are in scope — current tier, pool exhaustion frequency, and top-up spend — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: keep sending, spending, booking, deleting, and account changes behind allow once until a long clean record earns a narrow exception.

## Capability basis

This skill rests on documented Grok Bot capability, not on assumed features: [Capabilities](../../capabilities.md) ("Documented capabilities") documents named Bots working from one persistent shared cloud computer, with approval prompts and a shared weekly usage pool. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("Rules that prevent most harm"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: model selection per Bot task and the country availability list are NOT VERIFIED here — check the product before planning around them.

## Failure mode to watch

Paying for Ultra to run unread routines is waste at any tier.

## Related pages

- [Capabilities](../../capabilities.md)
- [Safety and privacy](../../safety-and-privacy.md)
- [Pricing and limits](../../pricing-and-limits.md)
- [All skills](../README.md)
