---
name: housing-search-draft-and-approve
description: "Housing Search Draft And Approve skill."
---

# Housing search — draft and approve

[OpenAI dots reference](../../README.md) | [Skills index](../README.md)

> Unofficial, original guidance for OpenAI dots, checked 2026-12-25. Product
> behaviour can change; where this page and official sources conflict, the
> official source wins. Unconfirmed product details are marked NOT VERIFIED.

## Purpose

Produce drafts that wait for your sign-off for housing search with your dot. The dot works from listing sites the dot browses in its cloud browser, watches for homes matching budget, area, and pet rules, and keeps you in control of contacting an agent or booking a viewing. This skill uses documented dots behaviour only: connected apps, scheduled checks, Activity review, Custom Rules, and approval before consequential action.

## Procedure

1. Give the dot your template or a past example you approved, plus the facts from listing sites the dot browses in its cloud browser.
2. Ask for the draft plus a short note on choices it made and facts it could not confirm.
3. Review names, amounts, dates, and recipients against the source evidence shown.
4. Approve, edit, or reject in the task; your edits teach the dot your standard for housing search.
5. Only after explicit approval may the dot proceed to contacting an agent or booking a viewing; approval covers that instance only.

## Approval boundary

Drafting is free; contacting an agent or booking a viewing always waits for explicit approval naming the recipient and content.

## Verification

Check the final sent/published version matches the approved draft; ask the dot to confirm with a link or copy.

## Skill notes

- Name: `housing-search-draft-and-approve`
- Surface: ChatGPT dot (desktop, web, or mobile); Slack where connected
- Keep the first run small; widen scope only after reviewing evidence in Activity.

## Worked example

Illustrative run (values invented for this example). Karim asks OpenAI dots to handle produce drafts that wait for your sign-off for housing search with your dot, supplying the question in one sentence, sources allowed (official docs first), a date cutoff of 2027-02-23, and what would change your decision. The agent works read-only/draft-only first and returns an answer with each load-bearing claim tied to a named source and date, disagreements between sources shown, and unknowns marked NOT VERIFIED. Mid-run, the step "Ask for the draft plus a short note on choices it made and facts it could not confirm" is where Karim checks the first small result against the source before anything proceeds. The draft waits; nothing consequential happens until the exact text/figures are approved. The run closes with check the final sent/published version matches the approved draft; ask the dot to confirm with a link or copy, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **A confident claim rests on a marketing page or an old version of the documentation.** Recovery: re-check against the current official source, date-stamp the claim, and downgrade anything unconfirmed to NOT VERIFIED. Record the correction against this skill's inputs (the question in one sentence, sources allowed (official docs first), a date cutoff of 2027-02-23, and what would change your decision) so the next run starts clean.
- **The approved draft is edited after approval and the edited version is what gets sent.** Recovery: diff sent vs approved; any post-approval change restarts the approval gate from scratch. Re-run only the affected part of produce drafts that wait for your sign-off for housing search with your dot, not the whole task, and compare against the first result.
- **Sources disagree and the summary silently picks one side.** Recovery: present both positions with their sources and say what evidence would settle it. Note it in the run log beside check the final sent/published version matches the approved draft; ask the dot to confirm with a link or copy, with the date it was caught.
- **The research answers a nearby question instead of the one that drives your decision.** Recovery: restate the decision question, map each finding to it, and drop findings that do not bear on it. Then re-check the promised evidence (check the final sent/published version matches the approved draft; ask the dot to confirm with a link or copy) before closing the run.
- **Known limit bites: Drafting is free; contacting an agent or booking a viewing always waits for explicit approval naming the recipient and content.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — check the final sent/published version matches the approved draft; ask the dot to confirm with a link or copy — checked against the source records, not the agent's summary.
- [ ] Open two cited sources yourself; the claims attributed to them must actually be there.
- [ ] Every NOT VERIFIED item is listed in one place, not scattered or softened.
- [ ] Each of the 5 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- Research reads; it does not sign up, pay, message or grant access on the way to an answer (in this skill: the question in one sentence, sources allowed (official docs first), a date cutoff of 2027-02-23, and what would change your decision).
- Personal data is not pasted into third-party tools to 'help' the research without your approval — applied here to produce drafts that wait for your sign-off for housing search with your dot.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in produce drafts that wait for your sign-off for housing search with your dot; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented OpenAI dots capability: proactive read-only research over connected apps plus the cloud browser, with follow-up actions under the normal approval rules (see [capabilities](../../capabilities.md)). Its safety posture follows the documented control stack in [safety and privacy](../../safety-and-privacy.md): review in Activity, Custom Rules, auto-review, and never pasting passwords or codes into the conversation (secure sign-in fills saved passwords without exposing them to the model). Anything beyond that documented basis for this skill — in particular exact quotas, the unpublished deeper-work allowance, plan/region rollout and any behaviour not stated in [capabilities](../../capabilities.md) — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.
