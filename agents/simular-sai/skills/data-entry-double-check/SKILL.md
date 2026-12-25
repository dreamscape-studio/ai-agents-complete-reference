---
name: data-entry-double-check
description: Verify entered records against source documents. Use with Simular Sai when this work recurs across apps or has no API.
---

# Data entry double-check

[Simular Sai overview](../../README.md) | [skills index](../README.md) | [Repository home](../../../../README.md)

> Unofficial, checked 2026-12-25. A reusable Skill text to adapt and upload under Abilities → Skills; not a Simular-published skill.

## When to use
Verify entered records against source documents.

## Machine and trust zone
Run it on your own Mac via BYOD when local files or Mac-only software are involved, accepting the machine must stay awake with the Sai Agent running. Keep this Skill's accounts on that machine only.

## Skill instructions (adapt, then upload)
1. Sample or fully re-read entered records against sources.
2. List field-level mismatches.
3. Correct nothing until approved.
4. Report error rate per field to target the next Skill edit.

## Approval boundary
Reading and drafting may run unattended; sending, paying, deleting, publishing and sign-ins stop in Sai Needs You for a human decision.

## Evidence and review
Completed Tasks Summary must reconcile with Artifacts and History; any silent retry or skipped item is reported, not buried. Spot-check the first three runs in Completed Tasks before trusting the cadence.

## Worked example

Illustrative scenario (invented details): two hundred form submissions that must land in a legacy system with no import function. The job: Verify entered records against source documents.

- **Input — Source named in the skill instructions:** "Sample or fully re-read entered records against sources" — that inbox/folder/system only, nothing adjacent.
- **Input — Machine and trust zone:** the cloud machine named for this job, with only this Skill's accounts signed in.
- **Input — Approval boundary:** record-changing or outbound steps pause in Sai Needs You with exact records shown.

Run: Simular Sai works the method in order — sample or fully re-read entered records against sources; then list field-level mismatches; then correct nothing until approved. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): completed Tasks Summary must reconcile with Artifacts and History; any silent retry or skipped item is reported, not buried. In this scenario that arrives as control totals plus a hand-checked sample, with ambiguous records queued, dated and checkable against the source in under a minute.

Boundary in play: reading and drafting may run unattended; sending, paying, deleting, publishing and sign-ins stop in Sai Needs You for a human decision. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Sample or fully re-read entered records against sources" goes wrong in that the extraction step silently misses or misreads a field (a date in an attachment, a negated clause, a second page). **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of data entry double-check.
- **Failure:** Duplicates are created because the run was repeated after an interruption. **Recovery:** make runs idempotent: check for an existing record before creating, and log what each run created; for data entry double-check, re-check source named in the skill instructions against the source before re-running.
- **Failure:** Records are matched on a fuzzy key and two different entities merge into one. **Recovery:** match on stable identifiers, queue ambiguous matches, and never merge on name similarity alone; here that means pausing data entry double-check and confirming source named in the skill instructions with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: completed Tasks Summary must reconcile with Artifacts and History; any silent retry or skipped item is reported, not buried.
- [ ] Inputs actually used were the ones named (source named in the skill instructions; machine and trust zone; approval boundary) — nothing extra was pulled in.
- [ ] Confirm ambiguous or failed items are queued with reasons, not dropped (for data entry double-check, against source named in the skill instructions).
- [ ] Reconcile record counts and control totals between source and destination (for data entry double-check, against source named in the skill instructions).
- [ ] Boundary held: reading and drafting may run unattended; sending, paying, deleting, publishing and sign-ins stop in Sai Needs You for a human decision.
- [ ] Uncertain, skipped or guessed items in data entry double-check are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- A second check (sample or double-entry) is built in for anything that feeds money, payroll or compliance — in data entry double-check this protects completed Tasks Summary must reconcile with Artifacts and History; any silent retry or skipped item is reported, not buried.
- Record-changing steps pause for approval with the exact records and amounts shown; read-only pulls may proceed.
- Exports of personal or financial data are minimised, stored in their proper home, and never left in downloads folders.
- Skill-specific boundary for data entry double-check: reading and drafting may run unattended; sending, paying, deleting, publishing and sign-ins stop in Sai Needs You for a human decision.

## Capability grounding and NOT VERIFIED

Grounding: [Simular Sai capabilities](../../capabilities.md) documents whole-desktop GUI work — browsers, desktop apps, file systems and terminals, with software that has no API as the headline case; [Simular Sai safety and privacy](../../safety-and-privacy.md) sets this boundary: draft-only by default for anything outbound — sending, paying, publishing and deleting stay approval-gated in Sai Needs You, even after a routine is trusted. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: neuro-symbolic replay savings (90% fewer tokens, ~1.5x fewer model calls) are vendor-reported and NOT independently verified here. Confirm the relevant entitlement, limit or behaviour in your own Simular Sai account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure behaviour
If a screen, login or field does not match this Skill, stop that item, screenshot the state in VM View, and queue the exact blocker in Sai Needs You. Never improvise a recipient, amount or destination.
