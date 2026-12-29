---
name: lindy-office-supply-ordering
description: "Office supply ordering with Lindy: ordering office supplies within budget and vendor rules."
---

# Office supply ordering — Lindy skill

> Unofficial community reference, checked 2026-12-25. Not affiliated with Lindy or its maker. Original writing under the repository MIT licence. Vendor claims are documented claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. See [capabilities](../../capabilities.md), [pricing and limits](../../pricing-and-limits.md) and [sources](../../sources.md).

## When to use

Use this when ordering office supplies within budget and vendor rules. It is grounded in Lindy's documented surfaces: Slack/Teams teammate work, connected inbox, calendar, CRM and documents, meeting notes, phone calls, routines, approval guardrails, per-active-user seats and the shared expiring credit pool. If your case needs a surface beyond those, treat that part as NOT VERIFIED and test it on a low-stakes task first.

## Inputs

- The goal for ordering office supplies within budget and vendor rules in one sentence, with deadline and timezone
- Source records or links Lindy should work from, and what it must not use
- Budget, volume or time ceiling, and how it counts toward your monthly limit
- The must-not list: people, merchants, data or terms that are out of bounds
- Where the order record with approvals will be filed outside Lindy

## Steps

1. Prepare the inputs below and state the goal for ordering office supplies within budget and vendor rules in one sentence with its deadline and ceiling.
2. Let Lindy do the reversible research and drafting steps, reporting gaps instead of guessing over them.
3. Check the draft or shortlist against the source before any committing step is attempted.
4. Pass the approval gate below explicitly; silence or a vague summary is never approval.
5. Verify the order record with approvals in the source system, log cost and outcome, and feed corrections back into standing rules.

## Approval gate

Stop and get an explicit yes before exceeding supply budgets. The approval request must show the exact action, recipient or merchant, full total or scope, timing, and cancellation or undo terms — never a vague summary. A first-time recipient, merchant, account or data class keeps its gate even if similar tasks were approved before.

## Evidence of done

Done means the order record with approvals exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Lindy's summary alone. Log cost or credit use and review minutes beside it.

## Limits and NOT VERIFIED

- Official pricing pages conflicted on the check date, so entry price and credits must be verified in workspace Billing or checkout; HIPAA use requires Enterprise with a signed BAA.
- Whether Lindy supports every detail of this exact case is NOT VERIFIED; confirm on official pages or with a low-stakes test before relying on it for money, deadlines or other people's data.
- The specific risk to design against here is exceeding supply budgets; if it happens, stop, preserve evidence, undo harm directly with the source, and change the standing rule before retrying.
## Worked example

Take a concrete case — an order that must arrive by a fixed date, with a firm total budget including delivery, two acceptable substitutes and one brand that is explicitly not acceptable.

You hand Lindy the brief in one message, supplying exactly the inputs this skill names:

- The goal for ordering office supplies within budget and vendor rules in one sentence, with deadline and timezone.
- Source records or links Lindy should work from, and what it must not use.
- Budget, volume or time ceiling, and how it counts toward your monthly limit.
- The must-not list: people, merchants, data or terms that are out of bounds.
- Where the order record with approvals will be filed outside Lindy.

The instruction names the outcome ("Use this when ordering office supplies within budget and vendor rules."), the ceiling (£40 where money applies), the decision point (within 48 hours) and the deadline (Thursday).

Lindy works the reversible steps first — in this skill that includes: check the draft or shortlist against the source before any committing step is attempted. It reports options and evidence before any committing step, not after.

Approval moment: Stop and get an explicit yes before exceeding supply budgets. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: the order record with approvals exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Lindy's summary alone. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **Wrong item, painful return.** Size, model or specification differs from what was needed. Recovery: check the exact SKU/spec on the confirmation before dispatch where possible, and keep packaging/receipts until the return window closes.
- **Substitution or upsell breaks the brief.** The basket quietly gains a pricier variant, warranty or membership. Recovery: compare the final basket line by line against the brief before paying, remove additions, and require basket read-back on the approval step.
- **Delivery promise missed.** The quoted date was marketing copy, not a committed slot. Recovery: get the committed date/window in the order confirmation, plan the fallback while cancellation is still free, and record the merchant's remedy terms.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: the order record with approvals exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Lindy's summary alone.
- [ ] Approval gate respected: stop and get an explicit yes before exceeding supply budgets. Confirm the approval you gave matches what was actually executed.
- [ ] The charge on the statement equals the confirmed total.
- [ ] Order confirmation matches the approved items, quantities, total and delivery window.
- [ ] Return/refund terms and deadlines are recorded with the order reference.
- [ ] Cost accounted: credits drawn from the shared monthly pool and seats consumed, checked in workspace Billing, compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- The approval shows the full basket, delivery fees and total; no stored card is charged on a vague 'order it'.
- Delivery address and recipient details are shared only with the merchant fulfilling the order.
- Age-restricted, regulated or high-value goods follow the merchant's verification rules; the agent never works around them.
- Lindy acts inside shared Slack/Teams threads where anyone using it takes a billed seat; keep write actions behind the approval guardrails and never let a shared channel become an unreviewed send path.

## Documented capability grounding

No single documented capability in [capabilities](../../capabilities.md) maps cleanly onto this exact skill, so treat the fit as NOT VERIFIED: confirm the surface exists on official pages or with a low-stakes test before relying on it.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Lindy: Lindy docs warn it can make mistakes, so unattended correctness of this workflow is NOT VERIFIED.

Skill-specific limit already recorded above: Official pricing pages conflicted on the check date, so entry price and credits must be verified in workspace Billing or checkout; HIPAA use requires Enterprise with a signed BAA.

## Related

- [All Lindy skills](../README.md)
- [Lindy overview](../../README.md)
- [Safety and privacy](../../safety-and-privacy.md)
