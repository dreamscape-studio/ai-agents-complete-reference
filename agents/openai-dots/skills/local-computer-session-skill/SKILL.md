---
name: local-computer-session-skill
description: "Skill: optional local computer session for OpenAI dots — using local files or local browser only while the desktop app stays open. Use when you need to perform repeatably as a named skill this work with an explicit approval gate and evidence."
---

# Skill: optional local computer session — OpenAI dots

[OpenAI dots overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md) | [Pricing and limits](../../pricing-and-limits.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with OpenAI. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date (2026-12-25). Original writing under the repository MIT licence; no vendor text is copied.

## When to use

Use this to perform repeatably as a named skill using local files or local browser only while the desktop app stays open — with OpenAI dots, working through Activity View, the dot's cloud computer and browser, connected apps through plugins, Custom Rules, and auto-review. It fits when the inputs below are available and a named human owns the approval gate. Do not use it for emergencies or for decisions a qualified professional must make.

## Inputs

- folders in scope, session window, revoke time
- The surfaces allowed, named explicitly; everything not named is off-limits.
- Your approval-gate wording, budget or usage ceiling, and deadline with time zone.
- Where the evidence must be returned so you can check it in under a minute.

## Steps

1. Frame it in one message: goal (using local files or local browser only while the desktop app stays open), inputs (folders in scope, session window, revoke time), surfaces allowed (Activity View, the dot's cloud computer and browser, connected apps through plugins, Custom Rules, and auto-review), and the approval gate.
2. Start read-only or draft-only. Ask your dot to show its plan and the sources it will use before it changes anything.
3. Review the first small result against the source records, not against the summary. Correct errors in the same thread so the correction is on record.
4. Only after your explicit yes may it proceed past the gate (sending, spending, deleting, sharing, or granting new access). If any total, recipient, date, or term changes after your yes, it must ask again from scratch.
5. Close the loop: collect the evidence (list of local files touched), record cost or usage, and write down what to do differently next run.

## Skill contract

- **Trigger:** you ask for using local files or local browser only while the desktop app stays open, or the named schedule fires.
- **Never:** sending, spending, deleting, sharing, or granting new access without your explicit yes; never invent missing inputs.
- **Always:** return list of local files touched, name unknowns, and record corrections.

## Approval gate

Stop and ask for an explicit yes before sending, spending, deleting, sharing, or granting new access. The yes must quote the exact total, recipient, date, or term involved. Silence, a previous yes, or a yes to a different version is not approval. Anything that changes after approval restarts the gate.

## Evidence of done

- list of local files touched
- A short log: what was done, what it cost or consumed, what remains open, and what was corrected.
- Unknowns named as unknown, never filled in by guessing.

## Limits and NOT VERIFIED

- local access is off by default and stops when the computer or app closes
- Documented capability is a vendor claim checked on 2026-12-25, not independently tested performance; test on low-stakes work first.
- Exact quotas, availability by plan, region, or rollout, and any behaviour not stated in [capabilities](../../capabilities.md) are NOT VERIFIED.
- Pricing basis: Plus/Pro/Business plan terms and the unpublished deeper-work allowance; confirm current terms in [pricing and limits](../../pricing-and-limits.md) before paying.

## Worked example

Illustrative run (values invented for this example). Karim asks OpenAI dots to handle using local files or local browser only while the desktop app stays open, supplying folders in scope, session window, revoke time. Concretely that means host details you control (OS, install path, current version), the change window on 2027-02-08, and a snapshot/backup taken before anything changes. The agent works read-only/draft-only first and returns the change applied in the named window with before/after state recorded, a verification result (health check, hash, log excerpt), and a rollback path that was actually identified. Mid-run, the step "Start read-only or draft-only. Ask your dot to show its plan and the sources it will use before it changes anything" is where Karim checks the first small result against the source before anything proceeds. Run as the named skill, the same inputs and gate apply every time, so runs are comparable. The run closes with list of local files touched, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **The change works but a side effect appears later (a channel drops, a schedule stops, a bind address widens).** Recovery: compare after-state against the pre-change snapshot, roll back the specific setting, and re-verify each surface. Record the correction against this skill's inputs (folders in scope, session window, revoke time) so the next run starts clean.
- **The named skill is invoked with missing inputs and fills the gaps by guessing.** Recovery: stop at the missing input, name it, and resume only when it is supplied — invented inputs invalidate the evidence. Re-run only the affected part of using local files or local browser only while the desktop app stays open, not the whole task, and compare against the first result.
- **A command or config key from documentation does not exist in your installed release.** Recovery: stop, check the installed version's own docs/help, and mark the documented step NOT VERIFIED for your release instead of improvising. Note it in the run log beside list of local files touched, with the date it was caught.
- **The backup/snapshot turns out to be incomplete or unrestorable when needed.** Recovery: test-restore into a scratch location, fix the scope, and only then proceed with the change. Then re-check the promised evidence (list of local files touched) before closing the run.
- **Known limit bites: Local access is off by default and stops when the computer or app closes.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — list of local files touched — checked against the source records, not the agent's summary.
- [ ] Before/after state is recorded and diffed; health checks pass on the surfaces you actually use.
- [ ] Rollback was identified (and ideally rehearsed), not merely assumed.
- [ ] Each of the 5 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- Never expose the service beyond a trusted network without strong authentication, and never paste passwords, one-time codes or full credentials into chat (in this skill: folders in scope, session window, revoke time).
- Widening tool/channel/host access needs a named reason and your explicit approval; least privilege is the default — applied here to using local files or local browser only while the desktop app stays open.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in using local files or local browser only while the desktop app stays open; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented OpenAI dots capability: the optional local computer via the ChatGPT desktop app (off by default, revocable) and the sandboxed cloud computer (see [capabilities](../../capabilities.md)). Its safety posture follows the documented control stack in [safety and privacy](../../safety-and-privacy.md): review in Activity, Custom Rules, auto-review, and never pasting passwords or codes into the conversation (secure sign-in fills saved passwords without exposing them to the model). Anything beyond that documented basis for this skill — in particular exact quotas, the unpublished deeper-work allowance, plan/region rollout and any behaviour not stated in [capabilities](../../capabilities.md) — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.

## Related

- [OpenAI dots overview](../../README.md)
- [Skills index](../README.md)
- [Capabilities](../../capabilities.md) · [Safety and privacy](../../safety-and-privacy.md) · [Sources](../../sources.md)
