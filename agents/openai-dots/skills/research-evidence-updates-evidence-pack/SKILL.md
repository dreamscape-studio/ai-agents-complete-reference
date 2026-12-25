---
name: research-evidence-updates-evidence-pack
description: "Research Evidence Updates Evidence Pack skill."
---

# Research evidence updates — evidence pack

[OpenAI dots reference](../../README.md) | [Skills index](../README.md)

> Unofficial, original guidance for OpenAI dots, checked 2026-12-25. Product
> behaviour can change; where this page and official sources conflict, the
> official source wins. Unconfirmed product details are marked NOT VERIFIED.

## Purpose

Assemble an auditable evidence pack before a decision for research evidence updates with your dot. The dot works from new data arriving in connected sources, watches for conclusions changed by new evidence, and keeps you in control of replacing a shared report or figure. This skill uses documented dots behaviour only: connected apps, scheduled checks, Activity review, Custom Rules, and approval before consequential action.

## Procedure

1. Ask the dot to gather the relevant records from new data arriving in connected sources about conclusions changed by new evidence, with links to each source.
2. Require a table: claim, source, date, and confidence; flag anything inferred rather than observed.
3. Ask what evidence would change the conclusion, and whether the dot looked for it.
4. Review the pack in Activity; open at least the load-bearing sources yourself.
5. Save the pack with the decision so a later reviewer can retrace it.

## Approval boundary

Evidence gathering is read-only. Acting on the evidence — especially replacing a shared report or figure — needs separate approval.

## Verification

Spot-check two claims against their sources. If either fails, send the pack back with the correction in the task.

## Skill notes

- Name: `research-evidence-updates-evidence-pack`
- Surface: ChatGPT dot (desktop, web, or mobile); Slack where connected
- Keep the first run small; widen scope only after reviewing evidence in Activity.

## Worked example

Illustrative run (values invented for this example). Priya asks OpenAI dots to handle assemble an auditable evidence pack before a decision for research evidence updates with your dot, supplying host details you control (OS, install path, current version), the change window on 2027-01-22, and a snapshot/backup taken before anything changes. The agent works read-only/draft-only first and returns the change applied in the named window with before/after state recorded, a verification result (health check, hash, log excerpt), and a rollback path that was actually identified. Mid-run, the step "Require a table: claim, source, date, and confidence; flag anything inferred rather than observed" is where Priya checks the first small result against the source before anything proceeds. The pack is assembled so the outcome can be checked in under a minute, sources first. The run closes with spot-check two claims against their sources, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **The change works but a side effect appears later (a channel drops, a schedule stops, a bind address widens).** Recovery: compare after-state against the pre-change snapshot, roll back the specific setting, and re-verify each surface. Re-run only the affected part of assemble an auditable evidence pack before a decision for research evidence updates with your dot, not the whole task, and compare against the first result.
- **A command or config key from documentation does not exist in your installed release.** Recovery: stop, check the installed version's own docs/help, and mark the documented step NOT VERIFIED for your release instead of improvising. Note it in the run log beside spot-check two claims against their sources, with the date it was caught.
- **The pack proves activity (screenshots, logs) but not the outcome that matters.** Recovery: rebuild the pack around the outcome evidence first, with activity logs as supporting material only. Then re-check the promised evidence (spot-check two claims against their sources) before closing the run.
- **The backup/snapshot turns out to be incomplete or unrestorable when needed.** Recovery: test-restore into a scratch location, fix the scope, and only then proceed with the change. Record the correction against this skill's inputs (host details you control (OS, install path, current version), the change window on 2027-01-22, and a snapshot/backup taken before anything changes) so the next run starts clean.
- **Known limit bites: Evidence gathering is read-only.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — spot-check two claims against their sources — checked against the source records, not the agent's summary.
- [ ] Before/after state is recorded and diffed; health checks pass on the surfaces you actually use.
- [ ] Rollback was identified (and ideally rehearsed), not merely assumed.
- [ ] Each of the 5 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- Never expose the service beyond a trusted network without strong authentication, and never paste passwords, one-time codes or full credentials into chat (in this skill: host details you control (OS, install path, current version), the change window on 2027-01-22, and a snapshot/backup taken before anything changes).
- Widening tool/channel/host access needs a named reason and your explicit approval; least privilege is the default — applied here to assemble an auditable evidence pack before a decision for research evidence updates with your dot.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in assemble an auditable evidence pack before a decision for research evidence updates with your dot; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented OpenAI dots capability: the optional local computer via the ChatGPT desktop app (off by default, revocable) and the sandboxed cloud computer (see [capabilities](../../capabilities.md)). Its safety posture follows the documented control stack in [safety and privacy](../../safety-and-privacy.md): review in Activity, Custom Rules, auto-review, and never pasting passwords or codes into the conversation (secure sign-in fills saved passwords without exposing them to the model). Anything beyond that documented basis for this skill — in particular exact quotas, the unpublished deeper-work allowance, plan/region rollout and any behaviour not stated in [capabilities](../../capabilities.md) — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.
