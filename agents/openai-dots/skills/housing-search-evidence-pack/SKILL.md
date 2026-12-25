---
name: housing-search-evidence-pack
description: "Housing Search Evidence Pack skill."
---

# Housing search — evidence pack

[OpenAI dots reference](../../README.md) | [Skills index](../README.md)

> Unofficial, original guidance for OpenAI dots, checked 2026-12-25. Product
> behaviour can change; where this page and official sources conflict, the
> official source wins. Unconfirmed product details are marked NOT VERIFIED.

## Purpose

Assemble an auditable evidence pack before a decision for housing search with your dot. The dot works from listing sites the dot browses in its cloud browser, watches for homes matching budget, area, and pet rules, and keeps you in control of contacting an agent or booking a viewing. This skill uses documented dots behaviour only: connected apps, scheduled checks, Activity review, Custom Rules, and approval before consequential action.

## Procedure

1. Ask the dot to gather the relevant records from listing sites the dot browses in its cloud browser about homes matching budget, area, and pet rules, with links to each source.
2. Require a table: claim, source, date, and confidence; flag anything inferred rather than observed.
3. Ask what evidence would change the conclusion, and whether the dot looked for it.
4. Review the pack in Activity; open at least the load-bearing sources yourself.
5. Save the pack with the decision so a later reviewer can retrace it.

## Approval boundary

Evidence gathering is read-only. Acting on the evidence — especially contacting an agent or booking a viewing — needs separate approval.

## Verification

Spot-check two claims against their sources. If either fails, send the pack back with the correction in the task.

## Skill notes

- Name: `housing-search-evidence-pack`
- Surface: ChatGPT dot (desktop, web, or mobile); Slack where connected
- Keep the first run small; widen scope only after reviewing evidence in Activity.

## Worked example

Illustrative run (values invented for this example). Jonas asks OpenAI dots to handle assemble an auditable evidence pack before a decision for housing search with your dot, supplying the question in one sentence, sources allowed (official docs first), a date cutoff of 2027-04-22, and what would change your decision. The agent works read-only/draft-only first and returns an answer with each load-bearing claim tied to a named source and date, disagreements between sources shown, and unknowns marked NOT VERIFIED. Mid-run, the step "Require a table: claim, source, date, and confidence; flag anything inferred rather than observed" is where Jonas checks the first small result against the source before anything proceeds. The pack is assembled so the outcome can be checked in under a minute, sources first. The run closes with spot-check two claims against their sources, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **A confident claim rests on a marketing page or an old version of the documentation.** Recovery: re-check against the current official source, date-stamp the claim, and downgrade anything unconfirmed to NOT VERIFIED. Note it in the run log beside spot-check two claims against their sources, with the date it was caught.
- **Sources disagree and the summary silently picks one side.** Recovery: present both positions with their sources and say what evidence would settle it. Then re-check the promised evidence (spot-check two claims against their sources) before closing the run.
- **The research answers a nearby question instead of the one that drives your decision.** Recovery: restate the decision question, map each finding to it, and drop findings that do not bear on it. Record the correction against this skill's inputs (the question in one sentence, sources allowed (official docs first), a date cutoff of 2027-04-22, and what would change your decision) so the next run starts clean.
- **The pack proves activity (screenshots, logs) but not the outcome that matters.** Recovery: rebuild the pack around the outcome evidence first, with activity logs as supporting material only. Re-run only the affected part of assemble an auditable evidence pack before a decision for housing search with your dot, not the whole task, and compare against the first result.
- **Known limit bites: Evidence gathering is read-only.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — spot-check two claims against their sources — checked against the source records, not the agent's summary.
- [ ] Open two cited sources yourself; the claims attributed to them must actually be there.
- [ ] Every NOT VERIFIED item is listed in one place, not scattered or softened.
- [ ] Each of the 5 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- Research reads; it does not sign up, pay, message or grant access on the way to an answer (in this skill: the question in one sentence, sources allowed (official docs first), a date cutoff of 2027-04-22, and what would change your decision).
- Personal data is not pasted into third-party tools to 'help' the research without your approval — applied here to assemble an auditable evidence pack before a decision for housing search with your dot.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in assemble an auditable evidence pack before a decision for housing search with your dot; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented OpenAI dots capability: proactive read-only research over connected apps plus the cloud browser, with follow-up actions under the normal approval rules (see [capabilities](../../capabilities.md)). Its safety posture follows the documented control stack in [safety and privacy](../../safety-and-privacy.md): review in Activity, Custom Rules, auto-review, and never pasting passwords or codes into the conversation (secure sign-in fills saved passwords without exposing them to the model). Anything beyond that documented basis for this skill — in particular exact quotas, the unpublished deeper-work allowance, plan/region rollout and any behaviour not stated in [capabilities](../../capabilities.md) — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.
