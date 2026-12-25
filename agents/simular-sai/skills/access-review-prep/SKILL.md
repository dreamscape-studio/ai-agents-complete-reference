---
name: access-review-prep
description: Prepare a user-access review pack from admin consoles. Use with Simular Sai when this work recurs across apps or has no API.
---

# Access review preparation

[Simular Sai overview](../../README.md) | [skills index](../README.md) | [Repository home](../../../../README.md)

> Unofficial, checked 2026-12-25. A reusable Skill text to adapt and upload under Abilities → Skills; not a Simular-published skill.

## When to use
Prepare a user-access review pack from admin consoles.

## Machine and trust zone
Run it on your own Mac via BYOD when local files or Mac-only software are involved, accepting the machine must stay awake with the Sai Agent running. Keep this Skill's accounts on that machine only.

## Skill instructions (adapt, then upload)
1. List users and roles from the named consoles.
2. Flag dormant accounts and over-privileged roles.
3. Prepare the reviewer pack.
4. Revoke nothing without approval.

## Approval boundary
Anything that leaves the machine (message, payment, post, file share) is draft-only until approved in the app or by iMessage/SMS/Telegram.

## Evidence and review
Every changed record appears in a change list (before, after, source) attached to the task. Spot-check the first three runs in Completed Tasks before trusting the cadence.

## Worked example

Illustrative scenario (invented details): connecting a second mailbox and a calendar to an agent that already has one account, without widening access by accident. The job: Prepare a user-access review pack from admin consoles.

- **Input — Source named in the skill instructions:** "List users and roles from the named consoles" — that inbox/folder/system only, nothing adjacent.
- **Input — Machine and trust zone:** the cloud machine named for this job, with only this Skill's accounts signed in.
- **Input — Approval boundary:** record-changing or outbound steps pause in Sai Needs You with exact records shown.

Run: Simular Sai works the method in order — list users and roles from the named consoles; then flag dormant accounts and over-privileged roles; then prepare the reviewer pack. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): every changed record appears in a change list (before, after, source) attached to the task. In this scenario that arrives as a before/after list of connections and scopes, with dormant items flagged, dated and checkable against the source in under a minute.

Boundary in play: anything that leaves the machine (message, payment, post, file share) is draft-only until approved in the app or by iMessage/SMS/Telegram. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Prepare the reviewer pack" goes wrong in that the drafting step produces fluent text with one wrong fact (name, date, amount) that reads as authoritative. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of access review preparation.
- **Failure:** A connection is granted broader scope than the task needs (full mailbox instead of one folder, write instead of read). **Recovery:** grant the narrowest scope first, test, and widen only against a named need; record what was granted and why; for access review preparation, re-check source named in the skill instructions against the source before re-running.
- **Failure:** Export or exit is assumed possible but the data comes out incomplete or in an unusable form. **Recovery:** run the export before you depend on it and open the result to confirm it is complete and readable; in access review preparation specifically, compare the result with the evidence expected (every changed record appears in a change list (before, after, source) attached to the task) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: every changed record appears in a change list (before, after, source) attached to the task.
- [ ] Inputs actually used were the ones named (source named in the skill instructions; machine and trust zone; approval boundary) — nothing extra was pulled in.
- [ ] List active connections/sessions in the service itself and match them against your register (for access review preparation, against source named in the skill instructions).
- [ ] Confirm a revoked connection actually fails when tested, rather than trusting the settings screen (for access review preparation, against source named in the skill instructions).
- [ ] Boundary held: anything that leaves the machine (message, payment, post, file share) is draft-only until approved in the app or by iMessage/SMS/Telegram.
- [ ] Uncertain, skipped or guessed items in access review preparation are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Keep your own register of what is connected and your own copies of critical records, so exit is always possible — in access review preparation this protects every changed record appears in a change list (before, after, source) attached to the task.
- Least privilege by default: read-only before write, one account at a time, narrow scopes, revoke what you stop using.
- Passwords, one-time codes and recovery keys never go into chat, prompts or shared documents.
- Skill-specific boundary for access review preparation: anything that leaves the machine (message, payment, post, file share) is draft-only until approved in the app or by iMessage/SMS/Telegram.

## Capability grounding and NOT VERIFIED

This skill relies on whole-desktop GUI work — browsers, desktop apps, file systems and terminals, with software that has no API as the headline case, as documented in [Simular Sai capabilities](../../capabilities.md). The governing rule from [Simular Sai safety and privacy](../../safety-and-privacy.md) is: draft-only by default for anything outbound — sending, paying, publishing and deleting stay approval-gated in Sai Needs You, even after a routine is trusted.

NOT VERIFIED: enterprise SSO/RBAC/SOC 2 claims, retention periods and subprocessors were NOT VERIFIED in this pass. Confirm the relevant entitlement, limit or behaviour in your own Simular Sai account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure behaviour
If a screen, login or field does not match this Skill, stop that item, screenshot the state in VM View, and queue the exact blocker in Sai Needs You. Never improvise a recipient, amount or destination.
