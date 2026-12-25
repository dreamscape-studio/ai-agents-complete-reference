---
name: crm-hygiene-pass
description: Find duplicate, stale and incomplete CRM records and propose fixes. Use with Simular Sai when this work recurs across apps or has no API.
---

# CRM hygiene pass

[Simular Sai overview](../../README.md) | [skills index](../README.md) | [Repository home](../../../../README.md)

> Unofficial, checked 2026-12-25. A reusable Skill text to adapt and upload under Abilities → Skills; not a Simular-published skill.

## When to use
Find duplicate, stale and incomplete CRM records and propose fixes.

## Machine and trust zone
Run it on a dedicated cloud Windows computer, so the run continues with your laptop closed and its sessions stay isolated from your personal desktop. Keep this Skill's accounts on that machine only.

## Skill instructions (adapt, then upload)
1. Export or page through the named CRM view.
2. Group likely duplicates by domain/name.
3. List records missing owner, stage or next step.
4. Propose merge/keep decisions in a table.
5. Apply nothing until approved record by record.

## Approval boundary
Record-changing steps pause for approval with the exact records and amounts shown; read-only steps proceed.

## Evidence and review
Unverified items are marked as such in the output; Sai queues blockers instead of guessing owners, amounts or dates. Spot-check the first three runs in Completed Tasks before trusting the cadence.

## Worked example

Illustrative scenario (invented details): a weekly dashboard assembled from three systems that never quite agree with each other. The job: Find duplicate, stale and incomplete CRM records and propose fixes.

- **Input — Source named in the skill instructions:** "Export or page through the named CRM view" — that inbox/folder/system only, nothing adjacent.
- **Input — Machine and trust zone:** the cloud machine named for this job, with only this Skill's accounts signed in.
- **Input — Approval boundary:** record-changing or outbound steps pause in Sai Needs You with exact records shown.

Run: Simular Sai works the method in order — export or page through the named CRM view; then group likely duplicates by domain/name; then list records missing owner, stage or next step. The remaining steps (2 more) run only after that checkpoint.

Output (evidence of done): unverified items are marked as such in the output; Sai queues blockers instead of guessing owners, amounts or dates. In this scenario that arrives as a run log: records read, created, skipped and queued, with reasons, dated and checkable against the source in under a minute.

Boundary in play: record-changing steps pause for approval with the exact records and amounts shown; read-only steps proceed. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Export or page through the named CRM view" goes wrong in that the access step grants or copies more than the task needs, and the excess is invisible until reviewed. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of crm hygiene pass.
- **Failure:** A portal or legacy screen changes layout and entries land in the wrong fields. **Recovery:** stop on any screen that does not match the expected layout, screenshot it, and queue the blocker; for crm hygiene pass, re-check source named in the skill instructions against the source before re-running.
- **Failure:** A formula or mapping error propagates silently through every row of the output. **Recovery:** validate totals and a hand-checked sample before trusting the batch; a wrong rule is worse than a wrong row; in crm hygiene pass specifically, compare the result with the evidence expected (unverified items are marked as such in the output; Sai queues blockers instead of guessing owners, amounts or dates) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: unverified items are marked as such in the output; Sai queues blockers instead of guessing owners, amounts or dates.
- [ ] Inputs actually used were the ones named (source named in the skill instructions; machine and trust zone; approval boundary) — nothing extra was pulled in.
- [ ] Reconcile record counts and control totals between source and destination (for crm hygiene pass, against source named in the skill instructions).
- [ ] Hand-check a sample of rows end to end, including one edge case (for crm hygiene pass, against source named in the skill instructions).
- [ ] Boundary held: record-changing steps pause for approval with the exact records and amounts shown; read-only steps proceed.
- [ ] Uncertain, skipped or guessed items in crm hygiene pass are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Exports of personal or financial data are minimised, stored in their proper home, and never left in downloads folders — in crm hygiene pass this protects unverified items are marked as such in the output; Sai queues blockers instead of guessing owners, amounts or dates.
- A second check (sample or double-entry) is built in for anything that feeds money, payroll or compliance.
- Record-changing steps pause for approval with the exact records and amounts shown; read-only pulls may proceed.

## Capability grounding and NOT VERIFIED

Documented basis: whole-desktop GUI work — browsers, desktop apps, file systems and terminals, with software that has no API as the headline case (see [Simular Sai capabilities](../../capabilities.md)), bounded by this rule in [Simular Sai safety and privacy](../../safety-and-privacy.md): draft-only by default for anything outbound — sending, paying, publishing and deleting stay approval-gated in Sai Needs You, even after a routine is trusted.

NOT VERIFIED: neuro-symbolic replay savings (90% fewer tokens, ~1.5x fewer model calls) are vendor-reported and NOT independently verified here. Confirm the relevant entitlement, limit or behaviour in your own Simular Sai account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure behaviour
If a screen, login or field does not match this Skill, stop that item, screenshot the state in VM View, and queue the exact blocker in Sai Needs You. Never improvise a recipient, amount or destination.
