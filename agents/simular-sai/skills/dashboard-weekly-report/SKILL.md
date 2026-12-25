---
name: dashboard-weekly-report
description: Rebuild a recurring report from several dashboards in a fixed layout. Use with Simular Sai when this work recurs across apps or has no API.
---

# Weekly dashboard report rebuild

[Simular Sai overview](../../README.md) | [skills index](../README.md) | [Repository home](../../../../README.md)

> Unofficial, checked 2026-12-25. A reusable Skill text to adapt and upload under Abilities → Skills; not a Simular-published skill.

## When to use
Rebuild a recurring report from several dashboards in a fixed layout.

## Machine and trust zone
Run it on your own Windows PC via BYOD when a logged-in desktop app or local network resource is required, with sensitive apps closed first. Keep this Skill's accounts on that machine only.

## Skill instructions (adapt, then upload)
1. Open each named dashboard for the stated period.
2. Record source values in a separate tab with timestamps.
3. Rebuild the report in last week's layout.
4. Flag moves beyond the stated threshold.
5. Note any dashboard that failed to load instead of estimating.
6. Draft only.

## Approval boundary
Reading and drafting may run unattended; sending, paying, deleting, publishing and sign-ins stop in Sai Needs You for a human decision.

## Evidence and review
Completed Tasks Summary must reconcile with Artifacts and History; any silent retry or skipped item is reported, not buried. Spot-check the first three runs in Completed Tasks before trusting the cadence.

## Worked example

Illustrative scenario (invented details): a weekly dashboard assembled from three systems that never quite agree with each other. The job: Rebuild a recurring report from several dashboards in a fixed layout.

- **Input — Source named in the skill instructions:** "Open each named dashboard for the stated period" — that inbox/folder/system only, nothing adjacent.
- **Input — Machine and trust zone:** the cloud machine named for this job, with only this Skill's accounts signed in.
- **Input — Approval boundary:** record-changing or outbound steps pause in Sai Needs You with exact records shown.

Run: Simular Sai works the method in order — open each named dashboard for the stated period; then record source values in a separate tab with timestamps; then rebuild the report in last week's layout. The remaining steps (3 more) run only after that checkpoint.

Output (evidence of done): completed Tasks Summary must reconcile with Artifacts and History; any silent retry or skipped item is reported, not buried. In this scenario that arrives as a run log: records read, created, skipped and queued, with reasons, dated and checkable against the source in under a minute.

Boundary in play: reading and drafting may run unattended; sending, paying, deleting, publishing and sign-ins stop in Sai Needs You for a human decision. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Draft only" goes wrong in that the drafting step produces fluent text with one wrong fact (name, date, amount) that reads as authoritative. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of weekly dashboard report rebuild.
- **Failure:** A portal or legacy screen changes layout and entries land in the wrong fields. **Recovery:** stop on any screen that does not match the expected layout, screenshot it, and queue the blocker; here that means pausing weekly dashboard report rebuild and confirming source named in the skill instructions with the owner before continuing.
- **Failure:** Duplicates are created because the run was repeated after an interruption. **Recovery:** make runs idempotent: check for an existing record before creating, and log what each run created; here that means pausing weekly dashboard report rebuild and confirming source named in the skill instructions with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: completed Tasks Summary must reconcile with Artifacts and History; any silent retry or skipped item is reported, not buried.
- [ ] Inputs actually used were the ones named (source named in the skill instructions; machine and trust zone; approval boundary) — nothing extra was pulled in.
- [ ] Confirm ambiguous or failed items are queued with reasons, not dropped (for weekly dashboard report rebuild, against source named in the skill instructions).
- [ ] Hand-check a sample of rows end to end, including one edge case (for weekly dashboard report rebuild, against source named in the skill instructions).
- [ ] Boundary held: reading and drafting may run unattended; sending, paying, deleting, publishing and sign-ins stop in Sai Needs You for a human decision.
- [ ] Uncertain, skipped or guessed items in weekly dashboard report rebuild are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- A second check (sample or double-entry) is built in for anything that feeds money, payroll or compliance — in weekly dashboard report rebuild this protects completed Tasks Summary must reconcile with Artifacts and History; any silent retry or skipped item is reported, not buried.
- Record-changing steps pause for approval with the exact records and amounts shown; read-only pulls may proceed.
- Exports of personal or financial data are minimised, stored in their proper home, and never left in downloads folders.
- Skill-specific boundary for weekly dashboard report rebuild: reading and drafting may run unattended; sending, paying, deleting, publishing and sign-ins stop in Sai Needs You for a human decision.

## Capability grounding and NOT VERIFIED

This skill relies on Routines — a sentence plus a cadence, with proven one-off tasks set recurring in one click, as documented in [Simular Sai capabilities](../../capabilities.md). The governing rule from [Simular Sai safety and privacy](../../safety-and-privacy.md) is: draft-only by default for anything outbound — sending, paying, publishing and deleting stay approval-gated in Sai Needs You, even after a routine is trusted.

NOT VERIFIED: neuro-symbolic replay savings (90% fewer tokens, ~1.5x fewer model calls) are vendor-reported and NOT independently verified here. Confirm the relevant entitlement, limit or behaviour in your own Simular Sai account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure behaviour
If a screen, login or field does not match this Skill, stop that item, screenshot the state in VM View, and queue the exact blocker in Sai Needs You. Never improvise a recipient, amount or destination.
