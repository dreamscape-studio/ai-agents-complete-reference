---
name: research-evidence-updates-draft-and-approve
description: "Research Evidence Updates Draft And Approve skill."
---

# Research evidence updates — draft and approve

[OpenAI dots reference](../../README.md) | [Skills index](../README.md)

> Unofficial, original guidance for OpenAI dots, checked 2026-12-25. Product
> behaviour can change; where this page and official sources conflict, the
> official source wins. Unconfirmed product details are marked NOT VERIFIED.

## Purpose

Produce drafts that wait for your sign-off for research evidence updates with your dot. The dot works from new data arriving in connected sources, watches for conclusions changed by new evidence, and keeps you in control of replacing a shared report or figure. This skill uses documented dots behaviour only: connected apps, scheduled checks, Activity review, Custom Rules, and approval before consequential action.

## Procedure

1. Give the dot your template or a past example you approved, plus the facts from new data arriving in connected sources.
2. Ask for the draft plus a short note on choices it made and facts it could not confirm.
3. Review names, amounts, dates, and recipients against the source evidence shown.
4. Approve, edit, or reject in the task; your edits teach the dot your standard for research evidence updates.
5. Only after explicit approval may the dot proceed to replacing a shared report or figure; approval covers that instance only.

## Approval boundary

Drafting is free; replacing a shared report or figure always waits for explicit approval naming the recipient and content.

## Verification

Check the final sent/published version matches the approved draft; ask the dot to confirm with a link or copy.

## Skill notes

- Name: `research-evidence-updates-draft-and-approve`
- Surface: ChatGPT dot (desktop, web, or mobile); Slack where connected
- Keep the first run small; widen scope only after reviewing evidence in Activity.

## Worked example

Illustrative run (values invented for this example). Maya asks OpenAI dots to handle produce drafts that wait for your sign-off for research evidence updates with your dot, supplying host details you control (OS, install path, current version), the change window on 2027-01-25, and a snapshot/backup taken before anything changes. The agent works read-only/draft-only first and returns the change applied in the named window with before/after state recorded, a verification result (health check, hash, log excerpt), and a rollback path that was actually identified. Mid-run, the step "Ask for the draft plus a short note on choices it made and facts it could not confirm" is where Maya checks the first small result against the source before anything proceeds. The draft waits; nothing consequential happens until the exact text/figures are approved. The run closes with check the final sent/published version matches the approved draft; ask the dot to confirm with a link or copy, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **The approved draft is edited after approval and the edited version is what gets sent.** Recovery: diff sent vs approved; any post-approval change restarts the approval gate from scratch. Then re-check the promised evidence (check the final sent/published version matches the approved draft; ask the dot to confirm with a link or copy) before closing the run.
- **The change works but a side effect appears later (a channel drops, a schedule stops, a bind address widens).** Recovery: compare after-state against the pre-change snapshot, roll back the specific setting, and re-verify each surface. Record the correction against this skill's inputs (host details you control (OS, install path, current version), the change window on 2027-01-25, and a snapshot/backup taken before anything changes) so the next run starts clean.
- **A command or config key from documentation does not exist in your installed release.** Recovery: stop, check the installed version's own docs/help, and mark the documented step NOT VERIFIED for your release instead of improvising. Re-run only the affected part of produce drafts that wait for your sign-off for research evidence updates with your dot, not the whole task, and compare against the first result.
- **The backup/snapshot turns out to be incomplete or unrestorable when needed.** Recovery: test-restore into a scratch location, fix the scope, and only then proceed with the change. Note it in the run log beside check the final sent/published version matches the approved draft; ask the dot to confirm with a link or copy, with the date it was caught.
- **Known limit bites: Drafting is free; replacing a shared report or figure always waits for explicit approval naming the recipient and content.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — check the final sent/published version matches the approved draft; ask the dot to confirm with a link or copy — checked against the source records, not the agent's summary.
- [ ] Before/after state is recorded and diffed; health checks pass on the surfaces you actually use.
- [ ] Rollback was identified (and ideally rehearsed), not merely assumed.
- [ ] Each of the 5 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- Never expose the service beyond a trusted network without strong authentication, and never paste passwords, one-time codes or full credentials into chat (in this skill: host details you control (OS, install path, current version), the change window on 2027-01-25, and a snapshot/backup taken before anything changes).
- Widening tool/channel/host access needs a named reason and your explicit approval; least privilege is the default — applied here to produce drafts that wait for your sign-off for research evidence updates with your dot.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in produce drafts that wait for your sign-off for research evidence updates with your dot; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented OpenAI dots capability: the optional local computer via the ChatGPT desktop app (off by default, revocable) and the sandboxed cloud computer (see [capabilities](../../capabilities.md)). Its safety posture follows the documented control stack in [safety and privacy](../../safety-and-privacy.md): review in Activity, Custom Rules, auto-review, and never pasting passwords or codes into the conversation (secure sign-in fills saved passwords without exposing them to the model). Anything beyond that documented basis for this skill — in particular exact quotas, the unpublished deeper-work allowance, plan/region rollout and any behaviour not stated in [capabilities](../../capabilities.md) — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.
