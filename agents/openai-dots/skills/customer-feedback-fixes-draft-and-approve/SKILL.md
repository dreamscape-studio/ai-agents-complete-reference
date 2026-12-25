---
name: customer-feedback-fixes-draft-and-approve
description: "Customer Feedback Fixes Draft And Approve skill."
---

# Customer feedback fixes — draft and approve

[OpenAI dots reference](../../README.md) | [Skills index](../README.md)

> Unofficial, original guidance for OpenAI dots, checked 2026-12-25. Product
> behaviour can change; where this page and official sources conflict, the
> official source wins. Unconfirmed product details are marked NOT VERIFIED.

## Purpose

Produce drafts that wait for your sign-off for customer feedback fixes with your dot. The dot works from your feedback channel and code repository via connected apps, watches for recurring requests and bug reports, and keeps you in control of merging code or publishing a release. This skill uses documented dots behaviour only: connected apps, scheduled checks, Activity review, Custom Rules, and approval before consequential action.

## Procedure

1. Give the dot your template or a past example you approved, plus the facts from your feedback channel and code repository via connected apps.
2. Ask for the draft plus a short note on choices it made and facts it could not confirm.
3. Review names, amounts, dates, and recipients against the source evidence shown.
4. Approve, edit, or reject in the task; your edits teach the dot your standard for customer feedback fixes.
5. Only after explicit approval may the dot proceed to merging code or publishing a release; approval covers that instance only.

## Approval boundary

Drafting is free; merging code or publishing a release always waits for explicit approval naming the recipient and content.

## Verification

Check the final sent/published version matches the approved draft; ask the dot to confirm with a link or copy.

## Skill notes

- Name: `customer-feedback-fixes-draft-and-approve`
- Surface: ChatGPT dot (desktop, web, or mobile); Slack where connected
- Keep the first run small; widen scope only after reviewing evidence in Activity.

## Worked example

Illustrative run (values invented for this example). Maya asks OpenAI dots to handle produce drafts that wait for your sign-off for customer feedback fixes with your dot, supplying the last two statements/bills (e.g. $154 last cycle, $404 this cycle), a $34 alert threshold, and the account nickname (never the full number). The agent works read-only/draft-only first and returns a side-by-side table of old vs new amounts, the exact line items that changed, draft questions for the provider, and one recommended next step — with nothing paid, disputed or cancelled yet. Mid-run, the step "Ask for the draft plus a short note on choices it made and facts it could not confirm" is where Maya checks the first small result against the source before anything proceeds. The draft waits; nothing consequential happens until the exact text/figures are approved. The run closes with check the final sent/published version matches the approved draft; ask the dot to confirm with a link or copy, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **The approved draft is edited after approval and the edited version is what gets sent.** Recovery: diff sent vs approved; any post-approval change restarts the approval gate from scratch. Then re-check the promised evidence (check the final sent/published version matches the approved draft; ask the dot to confirm with a link or copy) before closing the run.
- **A charge is flagged that turns out to be a legitimate annual renewal or a tax/fee change.** Recovery: mark it explained with the source line cited, add it to the known-recurring list, and re-run so the same item is not flagged again next cycle. Record the correction against this skill's inputs (the last two statements/bills (e.g. $154 last cycle, $404 this cycle), a $34 alert threshold, and the account nickname (never the full number)) so the next run starts clean.
- **Amounts are read from a summary email instead of the statement, so a pending or reversed item distorts the total.** Recovery: reconcile against the statement itself, label pending items separately, and restate the difference before any provider contact. Re-run only the affected part of produce drafts that wait for your sign-off for customer feedback fixes with your dot, not the whole task, and compare against the first result.
- **The provider reply quotes a credit or new rate that never appears on the next bill.** Recovery: keep the promise in an open-items list with the promised date, and check the next statement line by line before closing the task. Note it in the run log beside check the final sent/published version matches the approved draft; ask the dot to confirm with a link or copy, with the date it was caught.
- **Known limit bites: Drafting is free; merging code or publishing a release always waits for explicit approval naming the recipient and content.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — check the final sent/published version matches the approved draft; ask the dot to confirm with a link or copy — checked against the source records, not the agent's summary.
- [ ] Every amount in the output traces to a statement/bill line you can point at, not to a summary.
- [ ] The threshold arithmetic is shown (new minus old), and any unexplained remainder is named, not rounded away.
- [ ] Each of the 5 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- Never share full card numbers, bank credentials or one-time codes in chat; account nicknames and last-four digits are enough for this work (in this skill: the last two statements/bills (e.g. $154 last cycle, $404 this cycle), a $34 alert threshold, and the account nickname (never the full number)).
- Read-only review never becomes a payment, dispute or plan-change instruction without a separate explicit approval naming the exact amount and recipient — applied here to produce drafts that wait for your sign-off for customer feedback fixes with your dot.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in produce drafts that wait for your sign-off for customer feedback fixes with your dot; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented OpenAI dots capability: connected apps through plugins and the dot's cloud browser, with approval before consequential action (the documented bill-increase and price-match workloads) (see [capabilities](../../capabilities.md)). Its safety posture follows the documented control stack in [safety and privacy](../../safety-and-privacy.md): review in Activity, Custom Rules, auto-review, and never pasting passwords or codes into the conversation (secure sign-in fills saved passwords without exposing them to the model). Anything beyond that documented basis for this skill — in particular exact quotas, the unpublished deeper-work allowance, plan/region rollout and any behaviour not stated in [capabilities](../../capabilities.md) — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.
