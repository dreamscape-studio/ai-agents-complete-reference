---
name: housing-search-recurring-watch
description: "Housing Search Recurring Watch skill."
---

# Housing search — recurring watch

[OpenAI dots reference](../../README.md) | [Skills index](../README.md)

> Unofficial, original guidance for OpenAI dots, checked 2026-12-25. Product
> behaviour can change; where this page and official sources conflict, the
> official source wins. Unconfirmed product details are marked NOT VERIFIED.

## Purpose

Set up a scheduled, read-only watch with a silence rule for housing search with your dot. The dot works from listing sites the dot browses in its cloud browser, watches for homes matching budget, area, and pet rules, and keeps you in control of contacting an agent or booking a viewing. This skill uses documented dots behaviour only: connected apps, scheduled checks, Activity review, Custom Rules, and approval before consequential action.

## Procedure

1. Ask the dot to check listing sites the dot browses in its cloud browser on a fixed schedule for homes matching budget, area, and pet rules; review the saved task in Scheduled.
2. Define the trigger precisely: threshold, keyword, sender, or change that counts.
3. Require silence when nothing changes, and a single consolidated update when something does.
4. Keep the watch read-only; any follow-up action needs your approval under your Custom Rules.
5. Set a review date to pause or delete the watch so it does not run forever by inertia.

## Approval boundary

A watch may read and report. It must not message third parties, spend, or change shared content without approval.

## Verification

After the first two runs, compare the dot's report against the source yourself; check for missed items and false alarms.

## Skill notes

- Name: `housing-search-recurring-watch`
- Surface: ChatGPT dot (desktop, web, or mobile); Slack where connected
- Keep the first run small; widen scope only after reviewing evidence in Activity.

## Worked example

Illustrative run (values invented for this example). Jonas asks OpenAI dots to handle set up a scheduled, read-only watch with a silence rule for housing search with your dot, supplying the question in one sentence, sources allowed (official docs first), a date cutoff of 2027-02-23, and what would change your decision. The agent works read-only/draft-only first and returns an answer with each load-bearing claim tied to a named source and date, disagreements between sources shown, and unknowns marked NOT VERIFIED. Mid-run, the step "Define the trigger precisely: threshold, keyword, sender, or change that counts" is where Jonas checks the first small result against the source before anything proceeds. This is one firing of the recurring watch; only changes from the last acknowledged state are reported. The run closes with after the first two runs, compare the dot's report against the source yourself; check for missed items and false alarms, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **A confident claim rests on a marketing page or an old version of the documentation.** Recovery: re-check against the current official source, date-stamp the claim, and downgrade anything unconfirmed to NOT VERIFIED. Note it in the run log beside after the first two runs, compare the dot's report against the source yourself; check for missed items and false alarms, with the date it was caught.
- **Sources disagree and the summary silently picks one side.** Recovery: present both positions with their sources and say what evidence would settle it. Then re-check the promised evidence (after the first two runs, compare the dot's report against the source yourself; check for missed items and false alarms) before closing the run.
- **The research answers a nearby question instead of the one that drives your decision.** Recovery: restate the decision question, map each finding to it, and drop findings that do not bear on it. Record the correction against this skill's inputs (the question in one sentence, sources allowed (official docs first), a date cutoff of 2027-02-23, and what would change your decision) so the next run starts clean.
- **The watch keeps firing on a condition that is already known and accepted, training you to ignore it.** Recovery: add a suppression/acknowledged state with an expiry, and report only changes from the acknowledged baseline. Re-run only the affected part of set up a scheduled, read-only watch with a silence rule for housing search with your dot, not the whole task, and compare against the first result.
- **Known limit bites: A watch may read and report.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — after the first two runs, compare the dot's report against the source yourself; check for missed items and false alarms — checked against the source records, not the agent's summary.
- [ ] Open two cited sources yourself; the claims attributed to them must actually be there.
- [ ] Every NOT VERIFIED item is listed in one place, not scattered or softened.
- [ ] Each of the 5 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- Research reads; it does not sign up, pay, message or grant access on the way to an answer (in this skill: the question in one sentence, sources allowed (official docs first), a date cutoff of 2027-02-23, and what would change your decision).
- Personal data is not pasted into third-party tools to 'help' the research without your approval — applied here to set up a scheduled, read-only watch with a silence rule for housing search with your dot.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in set up a scheduled, read-only watch with a silence rule for housing search with your dot; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented OpenAI dots capability: proactive read-only research over connected apps plus the cloud browser, with follow-up actions under the normal approval rules (see [capabilities](../../capabilities.md)). Its safety posture follows the documented control stack in [safety and privacy](../../safety-and-privacy.md): review in Activity, Custom Rules, auto-review, and never pasting passwords or codes into the conversation (secure sign-in fills saved passwords without exposing them to the model). Anything beyond that documented basis for this skill — in particular exact quotas, the unpublished deeper-work allowance, plan/region rollout and any behaviour not stated in [capabilities](../../capabilities.md) — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.
