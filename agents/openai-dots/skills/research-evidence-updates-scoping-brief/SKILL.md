---
name: research-evidence-updates-scoping-brief
description: "Research Evidence Updates Scoping Brief skill."
---

# Research evidence updates — scoping brief

[OpenAI dots reference](../../README.md) | [Skills index](../README.md)

> Unofficial, original guidance for OpenAI dots, checked 2026-12-25. Product
> behaviour can change; where this page and official sources conflict, the
> official source wins. Unconfirmed product details are marked NOT VERIFIED.

## Purpose

Write the delegation brief before any work starts for research evidence updates with your dot. The dot works from new data arriving in connected sources, watches for conclusions changed by new evidence, and keeps you in control of replacing a shared report or figure. This skill uses documented dots behaviour only: connected apps, scheduled checks, Activity review, Custom Rules, and approval before consequential action.

## Procedure

1. State the outcome for research evidence updates in one sentence and what evidence proves it is done.
2. List exactly which sources in new data arriving in connected sources the dot may read, and which it may change.
3. Set the approval line in Custom Rules: draft freely, ask before replacing a shared report or figure.
4. Ask for a first small deliverable from conclusions changed by new evidence and review it in Activity before widening scope.
5. Record the brief where you can reuse it; correct scope in the affected task, not in general chat.

## Approval boundary

No external action is authorised by a scoping brief. Approval to draft is not approval to send, spend, delete, or share.

## Verification

Re-read the brief as a stranger: could the dot tell what to ignore, when to stop, and what to bring back? If not, tighten it.

## Skill notes

- Name: `research-evidence-updates-scoping-brief`
- Surface: ChatGPT dot (desktop, web, or mobile); Slack where connected
- Keep the first run small; widen scope only after reviewing evidence in Activity.

## Worked example

Illustrative run (values invented for this example). Maya asks OpenAI dots to handle write the delegation brief before any work starts for research evidence updates with your dot, supplying host details you control (OS, install path, current version), the change window on 2027-03-06, and a snapshot/backup taken before anything changes. The agent works read-only/draft-only first and returns the change applied in the named window with before/after state recorded, a verification result (health check, hash, log excerpt), and a rollback path that was actually identified. Mid-run, the step "List exactly which sources in new data arriving in connected sources the dot may read, and which it may change" is where Maya checks the first small result against the source before anything proceeds. The brief itself is the deliverable here: scope, exclusions and the approval gate, before any execution. The run closes with re-read the brief as a stranger: could the dot tell what to ignore, when to stop, and what to bring back?, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **The brief scopes the work so broadly that the first run touches surfaces you never meant to include.** Recovery: cut the brief to the smallest useful scope, list excluded surfaces explicitly, and widen only after a reviewed first run. Then re-check the promised evidence (re-read the brief as a stranger: could the dot tell what to ignore, when to stop, and what to bring back?) before closing the run.
- **The change works but a side effect appears later (a channel drops, a schedule stops, a bind address widens).** Recovery: compare after-state against the pre-change snapshot, roll back the specific setting, and re-verify each surface. Record the correction against this skill's inputs (host details you control (OS, install path, current version), the change window on 2027-03-06, and a snapshot/backup taken before anything changes) so the next run starts clean.
- **A command or config key from documentation does not exist in your installed release.** Recovery: stop, check the installed version's own docs/help, and mark the documented step NOT VERIFIED for your release instead of improvising. Re-run only the affected part of write the delegation brief before any work starts for research evidence updates with your dot, not the whole task, and compare against the first result.
- **The backup/snapshot turns out to be incomplete or unrestorable when needed.** Recovery: test-restore into a scratch location, fix the scope, and only then proceed with the change. Note it in the run log beside re-read the brief as a stranger: could the dot tell what to ignore, when to stop, and what to bring back?, with the date it was caught.
- **Known limit bites: No external action is authorised by a scoping brief.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — re-read the brief as a stranger: could the dot tell what to ignore, when to stop, and what to bring back? — checked against the source records, not the agent's summary.
- [ ] Before/after state is recorded and diffed; health checks pass on the surfaces you actually use.
- [ ] Rollback was identified (and ideally rehearsed), not merely assumed.
- [ ] Each of the 5 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- Never expose the service beyond a trusted network without strong authentication, and never paste passwords, one-time codes or full credentials into chat (in this skill: host details you control (OS, install path, current version), the change window on 2027-03-06, and a snapshot/backup taken before anything changes).
- Widening tool/channel/host access needs a named reason and your explicit approval; least privilege is the default — applied here to write the delegation brief before any work starts for research evidence updates with your dot.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in write the delegation brief before any work starts for research evidence updates with your dot; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented OpenAI dots capability: the optional local computer via the ChatGPT desktop app (off by default, revocable) and the sandboxed cloud computer (see [capabilities](../../capabilities.md)). Its safety posture follows the documented control stack in [safety and privacy](../../safety-and-privacy.md): review in Activity, Custom Rules, auto-review, and never pasting passwords or codes into the conversation (secure sign-in fills saved passwords without exposing them to the model). Anything beyond that documented basis for this skill — in particular exact quotas, the unpublished deeper-work allowance, plan/region rollout and any behaviour not stated in [capabilities](../../capabilities.md) — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.
