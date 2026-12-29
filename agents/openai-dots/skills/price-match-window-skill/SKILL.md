---
name: price-match-window-skill
description: "Skill: price-match refund window tracking for OpenAI dots — watching a purchase for a price drop inside the policy window. Use when you need to perform repeatably as a named skill this work with an explicit approval gate and evidence."
---

# Skill: price-match refund window tracking — OpenAI dots

[OpenAI dots overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md) | [Pricing and limits](../../pricing-and-limits.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with OpenAI. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date (2026-12-25). Original writing under the repository MIT licence; no vendor text is copied.

## When to use

Use this to perform repeatably as a named skill watching a purchase for a price drop inside the policy window — with OpenAI dots, working through Activity View, the dot's cloud computer and browser, connected apps through plugins, Custom Rules, and auto-review. It fits when the inputs below are available and a named human owns the approval gate. Do not use it for emergencies or for decisions a qualified professional must make.

## Inputs

- receipt, policy terms, window end
- The surfaces allowed, named explicitly; everything not named is off-limits.
- Your approval-gate wording, budget or usage ceiling, and deadline with time zone.
- Where the evidence must be returned so you can check it in under a minute.

## Steps

1. Frame it in one message: goal (watching a purchase for a price drop inside the policy window), inputs (receipt, policy terms, window end), surfaces allowed (Activity View, the dot's cloud computer and browser, connected apps through plugins, Custom Rules, and auto-review), and the approval gate.
2. Start read-only or draft-only. Ask your dot to show its plan and the sources it will use before it changes anything.
3. Review the first small result against the source records, not against the summary. Correct errors in the same thread so the correction is on record.
4. Only after your explicit yes may it proceed past the gate (sending, spending, deleting, sharing, or granting new access). If any total, recipient, date, or term changes after your yes, it must ask again from scratch.
5. Close the loop: collect the evidence (price evidence and draft request), record cost or usage, and write down what to do differently next run.

## Skill contract

- **Trigger:** you ask for watching a purchase for a price drop inside the policy window, or the named schedule fires.
- **Never:** sending, spending, deleting, sharing, or granting new access without your explicit yes; never invent missing inputs.
- **Always:** return price evidence and draft request, name unknowns, and record corrections.

## Approval gate

Stop and ask for an explicit yes before sending, spending, deleting, sharing, or granting new access. The yes must quote the exact total, recipient, date, or term involved. Silence, a previous yes, or a yes to a different version is not approval. Anything that changes after approval restarts the gate.

## Evidence of done

- price evidence and draft request
- A short log: what was done, what it cost or consumed, what remains open, and what was corrected.
- Unknowns named as unknown, never filled in by guessing.

## Limits and NOT VERIFIED

- refund contact happens only with your approval
- Documented capability is a vendor claim checked on 2026-12-25, not independently tested performance; test on low-stakes work first.
- Exact quotas, availability by plan, region, or rollout, and any behaviour not stated in [capabilities](../../capabilities.md) are NOT VERIFIED.
- Pricing basis: Plus/Pro/Business plan terms and the unpublished deeper-work allowance; confirm current terms in [pricing and limits](../../pricing-and-limits.md) before paying.

## Worked example

Illustrative run (values invented for this example). Priya asks OpenAI dots to handle watching a purchase for a price drop inside the policy window, supplying receipt, policy terms, window end. Concretely that means the last two statements/bills (e.g. $220 last cycle, $410 this cycle), a $20 alert threshold, and the account nickname (never the full number). The agent works read-only/draft-only first and returns a side-by-side table of old vs new amounts, the exact line items that changed, draft questions for the provider, and one recommended next step — with nothing paid, disputed or cancelled yet. Mid-run, the step "Start read-only or draft-only. Ask your dot to show its plan and the sources it will use before it changes anything" is where Priya checks the first small result against the source before anything proceeds. Run as the named skill, the same inputs and gate apply every time, so runs are comparable. The run closes with price evidence and draft request, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **A charge is flagged that turns out to be a legitimate annual renewal or a tax/fee change.** Recovery: mark it explained with the source line cited, add it to the known-recurring list, and re-run so the same item is not flagged again next cycle. Re-run only the affected part of watching a purchase for a price drop inside the policy window, not the whole task, and compare against the first result.
- **Amounts are read from a summary email instead of the statement, so a pending or reversed item distorts the total.** Recovery: reconcile against the statement itself, label pending items separately, and restate the difference before any provider contact. Note it in the run log beside price evidence and draft request, with the date it was caught.
- **The named skill is invoked with missing inputs and fills the gaps by guessing.** Recovery: stop at the missing input, name it, and resume only when it is supplied — invented inputs invalidate the evidence. Then re-check the promised evidence (price evidence and draft request) before closing the run.
- **The provider reply quotes a credit or new rate that never appears on the next bill.** Recovery: keep the promise in an open-items list with the promised date, and check the next statement line by line before closing the task. Record the correction against this skill's inputs (receipt, policy terms, window end) so the next run starts clean.
- **Known limit bites: Refund contact happens only with your approval.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — price evidence and draft request — checked against the source records, not the agent's summary.
- [ ] Every amount in the output traces to a statement/bill line you can point at, not to a summary.
- [ ] The threshold arithmetic is shown (new minus old), and any unexplained remainder is named, not rounded away.
- [ ] Each of the 5 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- Never share full card numbers, bank credentials or one-time codes in chat; account nicknames and last-four digits are enough for this work (in this skill: receipt, policy terms, window end).
- Read-only review never becomes a payment, dispute or plan-change instruction without a separate explicit approval naming the exact amount and recipient — applied here to watching a purchase for a price drop inside the policy window.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in watching a purchase for a price drop inside the policy window; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented OpenAI dots capability: connected apps through plugins and the dot's cloud browser, with approval before consequential action (the documented bill-increase and price-match workloads) (see [capabilities](../../capabilities.md)). Its safety posture follows the documented control stack in [safety and privacy](../../safety-and-privacy.md): review in Activity, Custom Rules, auto-review, and never pasting passwords or codes into the conversation (secure sign-in fills saved passwords without exposing them to the model). Anything beyond that documented basis for this skill — in particular exact quotas, the unpublished deeper-work allowance, plan/region rollout and any behaviour not stated in [capabilities](../../capabilities.md) — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.

## Related

- [OpenAI dots overview](../../README.md)
- [Skills index](../README.md)
- [Capabilities](../../capabilities.md) · [Safety and privacy](../../safety-and-privacy.md) · [Sources](../../sources.md)
