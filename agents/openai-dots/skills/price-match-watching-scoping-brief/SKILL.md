---
name: price-match-watching-scoping-brief
description: "Price Match Watching Scoping Brief skill."
---

# Price-match watching — scoping brief

[OpenAI dots reference](../../README.md) | [Skills index](../README.md)

> Unofficial, original guidance for OpenAI dots, checked 2026-12-25. Product
> behaviour can change; where this page and official sources conflict, the
> official source wins. Unconfirmed product details are marked NOT VERIFIED.

## Purpose

Write the delegation brief before any work starts for price-match watching with your dot. The dot works from purchase confirmations in email and the store policy page, watches for price drops inside a price-match window, and keeps you in control of contacting the store or requesting a refund. This skill uses documented dots behaviour only: connected apps, scheduled checks, Activity review, Custom Rules, and approval before consequential action.

## Procedure

1. State the outcome for price-match watching in one sentence and what evidence proves it is done.
2. List exactly which sources in purchase confirmations in email and the store policy page the dot may read, and which it may change.
3. Set the approval line in Custom Rules: draft freely, ask before contacting the store or requesting a refund.
4. Ask for a first small deliverable from price drops inside a price-match window and review it in Activity before widening scope.
5. Record the brief where you can reuse it; correct scope in the affected task, not in general chat.

## Approval boundary

No external action is authorised by a scoping brief. Approval to draft is not approval to send, spend, delete, or share.

## Verification

Re-read the brief as a stranger: could the dot tell what to ignore, when to stop, and what to bring back? If not, tighten it.

## Skill notes

- Name: `price-match-watching-scoping-brief`
- Surface: ChatGPT dot (desktop, web, or mobile); Slack where connected
- Keep the first run small; widen scope only after reviewing evidence in Activity.

## Worked example

Illustrative run (values invented for this example). Priya asks OpenAI dots to handle write the delegation brief before any work starts for price-match watching with your dot, supplying the last two statements/bills (e.g. $204 last cycle, $494 this cycle), a $44 alert threshold, and the account nickname (never the full number). The agent works read-only/draft-only first and returns a side-by-side table of old vs new amounts, the exact line items that changed, draft questions for the provider, and one recommended next step — with nothing paid, disputed or cancelled yet. Mid-run, the step "List exactly which sources in purchase confirmations in email and the store policy page the dot may read, and which it may change" is where Priya checks the first small result against the source before anything proceeds. The brief itself is the deliverable here: scope, exclusions and the approval gate, before any execution. The run closes with re-read the brief as a stranger: could the dot tell what to ignore, when to stop, and what to bring back?, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **A charge is flagged that turns out to be a legitimate annual renewal or a tax/fee change.** Recovery: mark it explained with the source line cited, add it to the known-recurring list, and re-run so the same item is not flagged again next cycle. Re-run only the affected part of write the delegation brief before any work starts for price-match watching with your dot, not the whole task, and compare against the first result.
- **Amounts are read from a summary email instead of the statement, so a pending or reversed item distorts the total.** Recovery: reconcile against the statement itself, label pending items separately, and restate the difference before any provider contact. Note it in the run log beside re-read the brief as a stranger: could the dot tell what to ignore, when to stop, and what to bring back?, with the date it was caught.
- **The brief scopes the work so broadly that the first run touches surfaces you never meant to include.** Recovery: cut the brief to the smallest useful scope, list excluded surfaces explicitly, and widen only after a reviewed first run. Then re-check the promised evidence (re-read the brief as a stranger: could the dot tell what to ignore, when to stop, and what to bring back?) before closing the run.
- **The provider reply quotes a credit or new rate that never appears on the next bill.** Recovery: keep the promise in an open-items list with the promised date, and check the next statement line by line before closing the task. Record the correction against this skill's inputs (the last two statements/bills (e.g. $204 last cycle, $494 this cycle), a $44 alert threshold, and the account nickname (never the full number)) so the next run starts clean.
- **Known limit bites: No external action is authorised by a scoping brief.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — re-read the brief as a stranger: could the dot tell what to ignore, when to stop, and what to bring back? — checked against the source records, not the agent's summary.
- [ ] Every amount in the output traces to a statement/bill line you can point at, not to a summary.
- [ ] The threshold arithmetic is shown (new minus old), and any unexplained remainder is named, not rounded away.
- [ ] Each of the 5 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- Never share full card numbers, bank credentials or one-time codes in chat; account nicknames and last-four digits are enough for this work (in this skill: the last two statements/bills (e.g. $204 last cycle, $494 this cycle), a $44 alert threshold, and the account nickname (never the full number)).
- Read-only review never becomes a payment, dispute or plan-change instruction without a separate explicit approval naming the exact amount and recipient — applied here to write the delegation brief before any work starts for price-match watching with your dot.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in write the delegation brief before any work starts for price-match watching with your dot; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented OpenAI dots capability: connected apps through plugins and the dot's cloud browser, with approval before consequential action (the documented bill-increase and price-match workloads) (see [capabilities](../../capabilities.md)). Its safety posture follows the documented control stack in [safety and privacy](../../safety-and-privacy.md): review in Activity, Custom Rules, auto-review, and never pasting passwords or codes into the conversation (secure sign-in fills saved passwords without exposing them to the model). Anything beyond that documented basis for this skill — in particular exact quotas, the unpublished deeper-work allowance, plan/region rollout and any behaviour not stated in [capabilities](../../capabilities.md) — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.
