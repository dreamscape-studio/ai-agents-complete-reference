---
name: document-assembly
description: Assemble contracts/letters from a template plus variable data. Use with Simular Sai when this work recurs across apps or has no API.
---

# Document assembly from templates

[Simular Sai overview](../../README.md) | [skills index](../README.md) | [Repository home](../../../../README.md)

> Unofficial, checked 2026-12-25. A reusable Skill text to adapt and upload under Abilities → Skills; not a Simular-published skill.

## When to use
Assemble contracts/letters from a template plus variable data.

## Machine and trust zone
Run it on a cloud Linux computer if every app in the chain has a Linux/browser path, otherwise cloud Windows — decide from the app list, not habit. Keep this Skill's accounts on that machine only.

## Skill instructions (adapt, then upload)
1. Use the named template version only.
2. Insert variables from the source sheet.
3. Highlight any missing variable in the draft.
4. Save as draft for human review.
5. Never send for signature.

## Approval boundary
Record-changing steps pause for approval with the exact records and amounts shown; read-only steps proceed.

## Evidence and review
Unverified items are marked as such in the output; Sai queues blockers instead of guessing owners, amounts or dates. Spot-check the first three runs in Completed Tasks before trusting the cadence.

## Worked example

Illustrative scenario (invented details): moving a project archive between two machines without losing or silently altering anything. The job: Assemble contracts/letters from a template plus variable data.

- **Input — Source named in the skill instructions:** "Use the named template version only" — that inbox/folder/system only, nothing adjacent.
- **Input — Machine and trust zone:** the cloud machine named for this job, with only this Skill's accounts signed in.
- **Input — Approval boundary:** record-changing or outbound steps pause in Sai Needs You with exact records shown.

Run: Simular Sai works the method in order — use the named template version only; then insert variables from the source sheet; then highlight any missing variable in the draft. The remaining steps (2 more) run only after that checkpoint.

Output (evidence of done): unverified items are marked as such in the output; Sai queues blockers instead of guessing owners, amounts or dates. In this scenario that arrives as a manifest of files touched, checksums/counts, and anything skipped with its reason, dated and checkable against the source in under a minute.

Boundary in play: record-changing steps pause for approval with the exact records and amounts shown; read-only steps proceed. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Highlight any missing variable in the draft" goes wrong in that the drafting step produces fluent text with one wrong fact (name, date, amount) that reads as authoritative. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of document assembly from templates.
- **Failure:** Work happens on the only copy, so a bad edit cannot be undone. **Recovery:** snapshot or copy first, work on the copy, and keep the original until the result is verified; for document assembly from templates, re-check source named in the skill instructions against the source before re-running.
- **Failure:** A batch operation renames, moves or overwrites the wrong set because the pattern matched more than intended. **Recovery:** require a preview mapping every affected item before anything changes, and approve the mapping, not the intention; for document assembly from templates, re-check source named in the skill instructions against the source before re-running.

## Verification checklist

- [ ] Evidence exists and matches the brief: unverified items are marked as such in the output; Sai queues blockers instead of guessing owners, amounts or dates.
- [ ] Inputs actually used were the ones named (source named in the skill instructions; machine and trust zone; approval boundary) — nothing extra was pulled in.
- [ ] Compare counts before and after (files in, files out) and reconcile any difference by name (for document assembly from templates, against source named in the skill instructions).
- [ ] Open a sample of outputs and check content, not just filenames (for document assembly from templates, against source named in the skill instructions).
- [ ] Boundary held: record-changing steps pause for approval with the exact records and amounts shown; read-only steps proceed.
- [ ] Uncertain, skipped or guessed items in document assembly from templates are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Deletion and overwrite are approval-gated with the exact list shown; a preview table comes before any batch change — in document assembly from templates this protects unverified items are marked as such in the output; Sai queues blockers instead of guessing owners, amounts or dates.
- Secrets, credentials and personal documents are excluded from shared folders and from anything sent for summarisation.
- Originals are preserved until the transformed copy is verified; 'cleaned up' never means 'only copy destroyed'.
- Skill-specific boundary for document assembly from templates: record-changing steps pause for approval with the exact records and amounts shown; read-only steps proceed.

## Capability grounding and NOT VERIFIED

Documented basis: the example workloads Simular itself names (invoices into accounting with unpaid tracking, prospect lists into a CRM, dashboard reports, status chasing, spreadsheet and document work) (see [Simular Sai capabilities](../../capabilities.md)), bounded by this rule in [Simular Sai safety and privacy](../../safety-and-privacy.md): draft-only by default for anything outbound — sending, paying, publishing and deleting stay approval-gated in Sai Needs You, even after a routine is trusted.

NOT VERIFIED: neuro-symbolic replay savings (90% fewer tokens, ~1.5x fewer model calls) are vendor-reported and NOT independently verified here. Confirm the relevant entitlement, limit or behaviour in your own Simular Sai account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure behaviour
If a screen, login or field does not match this Skill, stop that item, screenshot the state in VM View, and queue the exact blocker in Sai Needs You. Never improvise a recipient, amount or destination.
