---
name: sales-proposal-upkeep-evidence-pack
description: "Sales Proposal Upkeep Evidence Pack skill."
---

# Sales proposal upkeep — evidence pack

[OpenAI dots reference](../../README.md) | [Skills index](../README.md)

> Unofficial, original guidance for OpenAI dots, checked 2026-12-25. Product
> behaviour can change; where this page and official sources conflict, the
> official source wins. Unconfirmed product details are marked NOT VERIFIED.

## Purpose

Assemble an auditable evidence pack before a decision for sales proposal upkeep with your dot. The dot works from customer requirements, account history, and product docs, watches for requirements that still need testing or answers, and keeps you in control of making a commitment to the customer. This skill uses documented dots behaviour only: connected apps, scheduled checks, Activity review, Custom Rules, and approval before consequential action.

## Procedure

1. Ask the dot to gather the relevant records from customer requirements, account history, and product docs about requirements that still need testing or answers, with links to each source.
2. Require a table: claim, source, date, and confidence; flag anything inferred rather than observed.
3. Ask what evidence would change the conclusion, and whether the dot looked for it.
4. Review the pack in Activity; open at least the load-bearing sources yourself.
5. Save the pack with the decision so a later reviewer can retrace it.

## Approval boundary

Evidence gathering is read-only. Acting on the evidence — especially making a commitment to the customer — needs separate approval.

## Verification

Spot-check two claims against their sources. If either fails, send the pack back with the correction in the task.

## Skill notes

- Name: `sales-proposal-upkeep-evidence-pack`
- Surface: ChatGPT dot (desktop, web, or mobile); Slack where connected
- Keep the first run small; widen scope only after reviewing evidence in Activity.

## Worked example

Illustrative run (values invented for this example). Karim asks OpenAI dots to handle assemble an auditable evidence pack before a decision for sales proposal upkeep with your dot, supplying the source material named explicitly (documents, threads, data export dated 2027-04-22), the audience, and the decision the output must support. The agent works read-only/draft-only first and returns a structured draft/brief where every claim traces to a named source, open questions are listed separately, and anything sent or published waits for your approval. Mid-run, the step "Require a table: claim, source, date, and confidence; flag anything inferred rather than observed" is where Karim checks the first small result against the source before anything proceeds. The pack is assembled so the outcome can be checked in under a minute, sources first. The run closes with spot-check two claims against their sources, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **A figure or quote is carried from an old version of the source after the source changed.** Recovery: re-pull from the current source, mark the changed lines, and note the version/date used. Record the correction against this skill's inputs (the source material named explicitly (documents, threads, data export dated 2027-04-22), the audience, and the decision the output must support) so the next run starts clean.
- **The pack proves activity (screenshots, logs) but not the outcome that matters.** Recovery: rebuild the pack around the outcome evidence first, with activity logs as supporting material only. Re-run only the affected part of assemble an auditable evidence pack before a decision for sales proposal upkeep with your dot, not the whole task, and compare against the first result.
- **The draft states a commitment (date, price, scope) that was only discussed, not agreed.** Recovery: downgrade it to 'proposed', cite who said what, and keep it out of anything external until agreed. Note it in the run log beside spot-check two claims against their sources, with the date it was caught.
- **Feedback is applied to the wrong version, so corrections vanish in the next draft.** Recovery: work from one named current version, log each correction against it, and diff before sending. Then re-check the promised evidence (spot-check two claims against their sources) before closing the run.
- **Known limit bites: Evidence gathering is read-only.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — spot-check two claims against their sources — checked against the source records, not the agent's summary.
- [ ] Spot-check three claims against their sources; each must match exactly, including numbers and dates.
- [ ] Open questions and assumptions are listed, not buried in confident prose.
- [ ] Each of the 5 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- Customer/colleague personal data and confidential figures stay within the named audience; widening distribution is a separate approval (in this skill: the source material named explicitly (documents, threads, data export dated 2027-04-22), the audience, and the decision the output must support).
- Nothing is sent, published or filed externally from a draft you have not approved in its final form — applied here to assemble an auditable evidence pack before a decision for sales proposal upkeep with your dot.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in assemble an auditable evidence pack before a decision for sales proposal upkeep with your dot; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented OpenAI dots capability: the dot's cloud computer and browser, delegation to ChatGPT Work/Codex tasks, and connected apps through plugins (see [capabilities](../../capabilities.md)). Its safety posture follows the documented control stack in [safety and privacy](../../safety-and-privacy.md): review in Activity, Custom Rules, auto-review, and never pasting passwords or codes into the conversation (secure sign-in fills saved passwords without exposing them to the model). Anything beyond that documented basis for this skill — in particular exact quotas, the unpublished deeper-work allowance, plan/region rollout and any behaviour not stated in [capabilities](../../capabilities.md) — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.
