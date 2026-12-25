---
name: sales-proposal-upkeep-recurring-watch
description: "Sales Proposal Upkeep Recurring Watch skill."
---

# Sales proposal upkeep — recurring watch

[OpenAI dots reference](../../README.md) | [Skills index](../README.md)

> Unofficial, original guidance for OpenAI dots, checked 2026-12-25. Product
> behaviour can change; where this page and official sources conflict, the
> official source wins. Unconfirmed product details are marked NOT VERIFIED.

## Purpose

Set up a scheduled, read-only watch with a silence rule for sales proposal upkeep with your dot. The dot works from customer requirements, account history, and product docs, watches for requirements that still need testing or answers, and keeps you in control of making a commitment to the customer. This skill uses documented dots behaviour only: connected apps, scheduled checks, Activity review, Custom Rules, and approval before consequential action.

## Procedure

1. Ask the dot to check customer requirements, account history, and product docs on a fixed schedule for requirements that still need testing or answers; review the saved task in Scheduled.
2. Define the trigger precisely: threshold, keyword, sender, or change that counts.
3. Require silence when nothing changes, and a single consolidated update when something does.
4. Keep the watch read-only; any follow-up action needs your approval under your Custom Rules.
5. Set a review date to pause or delete the watch so it does not run forever by inertia.

## Approval boundary

A watch may read and report. It must not message third parties, spend, or change shared content without approval.

## Verification

After the first two runs, compare the dot's report against the source yourself; check for missed items and false alarms.

## Skill notes

- Name: `sales-proposal-upkeep-recurring-watch`
- Surface: ChatGPT dot (desktop, web, or mobile); Slack where connected
- Keep the first run small; widen scope only after reviewing evidence in Activity.

## Worked example

Illustrative run (values invented for this example). Tom asks OpenAI dots to handle set up a scheduled, read-only watch with a silence rule for sales proposal upkeep with your dot, supplying the source material named explicitly (documents, threads, data export dated 2027-04-19), the audience, and the decision the output must support. The agent works read-only/draft-only first and returns a structured draft/brief where every claim traces to a named source, open questions are listed separately, and anything sent or published waits for your approval. Mid-run, the step "Define the trigger precisely: threshold, keyword, sender, or change that counts" is where Tom checks the first small result against the source before anything proceeds. This is one firing of the recurring watch; only changes from the last acknowledged state are reported. The run closes with after the first two runs, compare the dot's report against the source yourself; check for missed items and false alarms, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **A figure or quote is carried from an old version of the source after the source changed.** Recovery: re-pull from the current source, mark the changed lines, and note the version/date used. Note it in the run log beside after the first two runs, compare the dot's report against the source yourself; check for missed items and false alarms, with the date it was caught.
- **The draft states a commitment (date, price, scope) that was only discussed, not agreed.** Recovery: downgrade it to 'proposed', cite who said what, and keep it out of anything external until agreed. Then re-check the promised evidence (after the first two runs, compare the dot's report against the source yourself; check for missed items and false alarms) before closing the run.
- **Feedback is applied to the wrong version, so corrections vanish in the next draft.** Recovery: work from one named current version, log each correction against it, and diff before sending. Record the correction against this skill's inputs (the source material named explicitly (documents, threads, data export dated 2027-04-19), the audience, and the decision the output must support) so the next run starts clean.
- **The watch keeps firing on a condition that is already known and accepted, training you to ignore it.** Recovery: add a suppression/acknowledged state with an expiry, and report only changes from the acknowledged baseline. Re-run only the affected part of set up a scheduled, read-only watch with a silence rule for sales proposal upkeep with your dot, not the whole task, and compare against the first result.
- **Known limit bites: A watch may read and report.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — after the first two runs, compare the dot's report against the source yourself; check for missed items and false alarms — checked against the source records, not the agent's summary.
- [ ] Spot-check three claims against their sources; each must match exactly, including numbers and dates.
- [ ] Open questions and assumptions are listed, not buried in confident prose.
- [ ] Each of the 5 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- Customer/colleague personal data and confidential figures stay within the named audience; widening distribution is a separate approval (in this skill: the source material named explicitly (documents, threads, data export dated 2027-04-19), the audience, and the decision the output must support).
- Nothing is sent, published or filed externally from a draft you have not approved in its final form — applied here to set up a scheduled, read-only watch with a silence rule for sales proposal upkeep with your dot.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in set up a scheduled, read-only watch with a silence rule for sales proposal upkeep with your dot; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented OpenAI dots capability: the dot's cloud computer and browser, delegation to ChatGPT Work/Codex tasks, and connected apps through plugins (see [capabilities](../../capabilities.md)). Its safety posture follows the documented control stack in [safety and privacy](../../safety-and-privacy.md): review in Activity, Custom Rules, auto-review, and never pasting passwords or codes into the conversation (secure sign-in fills saved passwords without exposing them to the model). Anything beyond that documented basis for this skill — in particular exact quotas, the unpublished deeper-work allowance, plan/region rollout and any behaviour not stated in [capabilities](../../capabilities.md) — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.
