---
name: housing-search-scoping-brief
description: "Housing Search Scoping Brief skill."
---

# Housing search — scoping brief

[OpenAI dots reference](../../README.md) | [Skills index](../README.md)

> Unofficial, original guidance for OpenAI dots, checked 2026-12-25. Product
> behaviour can change; where this page and official sources conflict, the
> official source wins. Unconfirmed product details are marked NOT VERIFIED.

## Purpose

Write the delegation brief before any work starts for housing search with your dot. The dot works from listing sites the dot browses in its cloud browser, watches for homes matching budget, area, and pet rules, and keeps you in control of contacting an agent or booking a viewing. This skill uses documented dots behaviour only: connected apps, scheduled checks, Activity review, Custom Rules, and approval before consequential action.

## Procedure

1. State the outcome for housing search in one sentence and what evidence proves it is done.
2. List exactly which sources in listing sites the dot browses in its cloud browser the dot may read, and which it may change.
3. Set the approval line in Custom Rules: draft freely, ask before contacting an agent or booking a viewing.
4. Ask for a first small deliverable from homes matching budget, area, and pet rules and review it in Activity before widening scope.
5. Record the brief where you can reuse it; correct scope in the affected task, not in general chat.

## Approval boundary

No external action is authorised by a scoping brief. Approval to draft is not approval to send, spend, delete, or share.

## Verification

Re-read the brief as a stranger: could the dot tell what to ignore, when to stop, and what to bring back? If not, tighten it.

## Skill notes

- Name: `housing-search-scoping-brief`
- Surface: ChatGPT dot (desktop, web, or mobile); Slack where connected
- Keep the first run small; widen scope only after reviewing evidence in Activity.

## Worked example

Illustrative run (values invented for this example). Maya asks OpenAI dots to handle write the delegation brief before any work starts for housing search with your dot, supplying the question in one sentence, sources allowed (official docs first), a date cutoff of 2027-01-25, and what would change your decision. The agent works read-only/draft-only first and returns an answer with each load-bearing claim tied to a named source and date, disagreements between sources shown, and unknowns marked NOT VERIFIED. Mid-run, the step "List exactly which sources in listing sites the dot browses in its cloud browser the dot may read, and which it may change" is where Maya checks the first small result against the source before anything proceeds. The brief itself is the deliverable here: scope, exclusions and the approval gate, before any execution. The run closes with re-read the brief as a stranger: could the dot tell what to ignore, when to stop, and what to bring back?, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **The brief scopes the work so broadly that the first run touches surfaces you never meant to include.** Recovery: cut the brief to the smallest useful scope, list excluded surfaces explicitly, and widen only after a reviewed first run. Then re-check the promised evidence (re-read the brief as a stranger: could the dot tell what to ignore, when to stop, and what to bring back?) before closing the run.
- **A confident claim rests on a marketing page or an old version of the documentation.** Recovery: re-check against the current official source, date-stamp the claim, and downgrade anything unconfirmed to NOT VERIFIED. Record the correction against this skill's inputs (the question in one sentence, sources allowed (official docs first), a date cutoff of 2027-01-25, and what would change your decision) so the next run starts clean.
- **Sources disagree and the summary silently picks one side.** Recovery: present both positions with their sources and say what evidence would settle it. Re-run only the affected part of write the delegation brief before any work starts for housing search with your dot, not the whole task, and compare against the first result.
- **The research answers a nearby question instead of the one that drives your decision.** Recovery: restate the decision question, map each finding to it, and drop findings that do not bear on it. Note it in the run log beside re-read the brief as a stranger: could the dot tell what to ignore, when to stop, and what to bring back?, with the date it was caught.
- **Known limit bites: No external action is authorised by a scoping brief.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — re-read the brief as a stranger: could the dot tell what to ignore, when to stop, and what to bring back? — checked against the source records, not the agent's summary.
- [ ] Open two cited sources yourself; the claims attributed to them must actually be there.
- [ ] Every NOT VERIFIED item is listed in one place, not scattered or softened.
- [ ] Each of the 5 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- Research reads; it does not sign up, pay, message or grant access on the way to an answer (in this skill: the question in one sentence, sources allowed (official docs first), a date cutoff of 2027-01-25, and what would change your decision).
- Personal data is not pasted into third-party tools to 'help' the research without your approval — applied here to write the delegation brief before any work starts for housing search with your dot.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in write the delegation brief before any work starts for housing search with your dot; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented OpenAI dots capability: proactive read-only research over connected apps plus the cloud browser, with follow-up actions under the normal approval rules (see [capabilities](../../capabilities.md)). Its safety posture follows the documented control stack in [safety and privacy](../../safety-and-privacy.md): review in Activity, Custom Rules, auto-review, and never pasting passwords or codes into the conversation (secure sign-in fills saved passwords without exposing them to the model). Anything beyond that documented basis for this skill — in particular exact quotas, the unpublished deeper-work allowance, plan/region rollout and any behaviour not stated in [capabilities](../../capabilities.md) — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.
