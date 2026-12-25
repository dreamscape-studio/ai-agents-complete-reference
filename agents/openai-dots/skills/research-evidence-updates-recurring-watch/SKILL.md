---
name: research-evidence-updates-recurring-watch
description: "Research Evidence Updates Recurring Watch skill."
---

# Research evidence updates — recurring watch

[OpenAI dots reference](../../README.md) | [Skills index](../README.md)

> Unofficial, original guidance for OpenAI dots, checked 2026-12-25. Product
> behaviour can change; where this page and official sources conflict, the
> official source wins. Unconfirmed product details are marked NOT VERIFIED.

## Purpose

Set up a scheduled, read-only watch with a silence rule for research evidence updates with your dot. The dot works from new data arriving in connected sources, watches for conclusions changed by new evidence, and keeps you in control of replacing a shared report or figure. This skill uses documented dots behaviour only: connected apps, scheduled checks, Activity review, Custom Rules, and approval before consequential action.

## Procedure

1. Ask the dot to check new data arriving in connected sources on a fixed schedule for conclusions changed by new evidence; review the saved task in Scheduled.
2. Define the trigger precisely: threshold, keyword, sender, or change that counts.
3. Require silence when nothing changes, and a single consolidated update when something does.
4. Keep the watch read-only; any follow-up action needs your approval under your Custom Rules.
5. Set a review date to pause or delete the watch so it does not run forever by inertia.

## Approval boundary

A watch may read and report. It must not message third parties, spend, or change shared content without approval.

## Verification

After the first two runs, compare the dot's report against the source yourself; check for missed items and false alarms.

## Skill notes

- Name: `research-evidence-updates-recurring-watch`
- Surface: ChatGPT dot (desktop, web, or mobile); Slack where connected
- Keep the first run small; widen scope only after reviewing evidence in Activity.

## Worked example

Illustrative run (values invented for this example). Jonas asks OpenAI dots to handle set up a scheduled, read-only watch with a silence rule for research evidence updates with your dot, supplying host details you control (OS, install path, current version), the change window on 2027-06-24, and a snapshot/backup taken before anything changes. The agent works read-only/draft-only first and returns the change applied in the named window with before/after state recorded, a verification result (health check, hash, log excerpt), and a rollback path that was actually identified. Mid-run, the step "Define the trigger precisely: threshold, keyword, sender, or change that counts" is where Jonas checks the first small result against the source before anything proceeds. This is one firing of the recurring watch; only changes from the last acknowledged state are reported. The run closes with after the first two runs, compare the dot's report against the source yourself; check for missed items and false alarms, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **The change works but a side effect appears later (a channel drops, a schedule stops, a bind address widens).** Recovery: compare after-state against the pre-change snapshot, roll back the specific setting, and re-verify each surface. Note it in the run log beside after the first two runs, compare the dot's report against the source yourself; check for missed items and false alarms, with the date it was caught.
- **A command or config key from documentation does not exist in your installed release.** Recovery: stop, check the installed version's own docs/help, and mark the documented step NOT VERIFIED for your release instead of improvising. Then re-check the promised evidence (after the first two runs, compare the dot's report against the source yourself; check for missed items and false alarms) before closing the run.
- **The backup/snapshot turns out to be incomplete or unrestorable when needed.** Recovery: test-restore into a scratch location, fix the scope, and only then proceed with the change. Record the correction against this skill's inputs (host details you control (OS, install path, current version), the change window on 2027-06-24, and a snapshot/backup taken before anything changes) so the next run starts clean.
- **The watch keeps firing on a condition that is already known and accepted, training you to ignore it.** Recovery: add a suppression/acknowledged state with an expiry, and report only changes from the acknowledged baseline. Re-run only the affected part of set up a scheduled, read-only watch with a silence rule for research evidence updates with your dot, not the whole task, and compare against the first result.
- **Known limit bites: A watch may read and report.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — after the first two runs, compare the dot's report against the source yourself; check for missed items and false alarms — checked against the source records, not the agent's summary.
- [ ] Before/after state is recorded and diffed; health checks pass on the surfaces you actually use.
- [ ] Rollback was identified (and ideally rehearsed), not merely assumed.
- [ ] Each of the 5 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- Never expose the service beyond a trusted network without strong authentication, and never paste passwords, one-time codes or full credentials into chat (in this skill: host details you control (OS, install path, current version), the change window on 2027-06-24, and a snapshot/backup taken before anything changes).
- Widening tool/channel/host access needs a named reason and your explicit approval; least privilege is the default — applied here to set up a scheduled, read-only watch with a silence rule for research evidence updates with your dot.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in set up a scheduled, read-only watch with a silence rule for research evidence updates with your dot; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented OpenAI dots capability: the optional local computer via the ChatGPT desktop app (off by default, revocable) and the sandboxed cloud computer (see [capabilities](../../capabilities.md)). Its safety posture follows the documented control stack in [safety and privacy](../../safety-and-privacy.md): review in Activity, Custom Rules, auto-review, and never pasting passwords or codes into the conversation (secure sign-in fills saved passwords without exposing them to the model). Anything beyond that documented basis for this skill — in particular exact quotas, the unpublished deeper-work allowance, plan/region rollout and any behaviour not stated in [capabilities](../../capabilities.md) — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.
