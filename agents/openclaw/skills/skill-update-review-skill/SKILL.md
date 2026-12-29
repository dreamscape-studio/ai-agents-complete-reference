---
name: skill-update-review-skill
description: "Skill: skill update review before accepting for OpenClaw — diffing a skill update before it runs with old permissions. Use when you need to perform repeatably as a named skill this work with an explicit approval gate and evidence."
---

# Skill: skill update review before accepting — OpenClaw

[OpenClaw overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md) | [Pricing and limits](../../pricing-and-limits.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date (2026-12-25). Original writing under the repository MIT licence; no vendor text is copied.

## When to use

Use this to perform repeatably as a named skill diffing a skill update before it runs with old permissions — with OpenClaw, working through the self-hosted Gateway, Web Control UI, terminal, workspace files, channels, skills, and plugins. It fits when the inputs below are available and a named human owns the approval gate. Do not use it for emergencies or for decisions a qualified professional must make.

## Inputs

- old and new versions, permission changes
- The surfaces allowed, named explicitly; everything not named is off-limits.
- Your approval-gate wording, budget or usage ceiling, and deadline with time zone.
- Where the evidence must be returned so you can check it in under a minute.

## Steps

1. Frame it in one message: goal (diffing a skill update before it runs with old permissions), inputs (old and new versions, permission changes), surfaces allowed (the self-hosted Gateway, Web Control UI, terminal, workspace files, channels, skills, and plugins), and the approval gate.
2. Start read-only or draft-only. Ask your Gateway to show its plan and the sources it will use before it changes anything.
3. Review the first small result against the source records, not against the summary. Correct errors in the same thread so the correction is on record.
4. Only after your explicit yes may it proceed past the gate (exposing the Gateway, granting tools, installing skills, or changing channels and credentials). If any total, recipient, date, or term changes after your yes, it must ask again from scratch.
5. Close the loop: collect the evidence (update decision with diff summary), record cost or usage, and write down what to do differently next run.

## Skill contract

- **Trigger:** you ask for diffing a skill update before it runs with old permissions, or the named schedule fires.
- **Never:** exposing the Gateway, granting tools, installing skills, or changing channels and credentials without your explicit yes; never invent missing inputs.
- **Always:** return update decision with diff summary, name unknowns, and record corrections.

## Approval gate

Stop and ask for an explicit yes before exposing the Gateway, granting tools, installing skills, or changing channels and credentials. The yes must quote the exact total, recipient, date, or term involved. Silence, a previous yes, or a yes to a different version is not approval. Anything that changes after approval restarts the gate.

## Evidence of done

- update decision with diff summary
- A short log: what was done, what it cost or consumed, what remains open, and what was corrected.
- Unknowns named as unknown, never filled in by guessing.

## Limits and NOT VERIFIED

- updates can add permissions quietly
- Documented capability is a vendor claim checked on 2026-12-25, not independently tested performance; test on low-stakes work first.
- Exact quotas, availability by plan, region, or rollout, and any behaviour not stated in [capabilities](../../capabilities.md) are NOT VERIFIED.
- Pricing basis: free MIT software plus your model, hosting, hardware, and electricity costs; confirm current terms in [pricing and limits](../../pricing-and-limits.md) before paying.

## Worked example

Illustrative run (values invented for this example). Priya asks OpenClaw to handle diffing a skill update before it runs with old permissions, supplying old and new versions, permission changes. Concretely that means host details you control (OS, install path, current version), the change window on 2027-05-02, and a snapshot/backup taken before anything changes. The agent works read-only/draft-only first and returns the change applied in the named window with before/after state recorded, a verification result (health check, hash, log excerpt), and a rollback path that was actually identified. Mid-run, the step "Start read-only or draft-only. Ask your Gateway to show its plan and the sources it will use before it changes anything" is where Priya checks the first small result against the source before anything proceeds. Run as the named skill, the same inputs and gate apply every time, so runs are comparable. The run closes with update decision with diff summary, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **The change works but a side effect appears later (a channel drops, a schedule stops, a bind address widens).** Recovery: compare after-state against the pre-change snapshot, roll back the specific setting, and re-verify each surface. Re-run only the affected part of diffing a skill update before it runs with old permissions, not the whole task, and compare against the first result.
- **A command or config key from documentation does not exist in your installed release.** Recovery: stop, check the installed version's own docs/help, and mark the documented step NOT VERIFIED for your release instead of improvising. Note it in the run log beside update decision with diff summary, with the date it was caught.
- **The named skill is invoked with missing inputs and fills the gaps by guessing.** Recovery: stop at the missing input, name it, and resume only when it is supplied — invented inputs invalidate the evidence. Then re-check the promised evidence (update decision with diff summary) before closing the run.
- **The backup/snapshot turns out to be incomplete or unrestorable when needed.** Recovery: test-restore into a scratch location, fix the scope, and only then proceed with the change. Record the correction against this skill's inputs (old and new versions, permission changes) so the next run starts clean.
- **Known limit bites: Updates can add permissions quietly.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — update decision with diff summary — checked against the source records, not the agent's summary.
- [ ] Before/after state is recorded and diffed; health checks pass on the surfaces you actually use.
- [ ] Rollback was identified (and ideally rehearsed), not merely assumed.
- [ ] Each of the 5 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- Never expose the service beyond a trusted network without strong authentication, and never paste passwords, one-time codes or full credentials into chat (in this skill: old and new versions, permission changes).
- Widening tool/channel/host access needs a named reason and your explicit approval; least privilege is the default — applied here to diffing a skill update before it runs with old permissions.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in diffing a skill update before it runs with old permissions; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented OpenClaw capability: the self-hosted Gateway you install and harden yourself, with health checks, doctor and triage tooling, and Docker/Nix/npm/native installer paths (see [capabilities](../../capabilities.md)). Its safety posture follows the trust boundary in [safety and privacy](../../safety-and-privacy.md): you own hardening, third-party content is data not instructions, third-party skills are executable supply-chain risk, and one Gateway is not a strong boundary between mutually untrusted users. Anything beyond that documented basis for this skill — in particular exact commands, config keys and behaviour for your installed release, which change between versions — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.

## Related

- [OpenClaw overview](../../README.md)
- [Skills index](../README.md)
- [Capabilities](../../capabilities.md) · [Safety and privacy](../../safety-and-privacy.md) · [Sources](../../sources.md)
