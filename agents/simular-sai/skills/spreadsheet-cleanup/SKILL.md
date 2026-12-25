---
name: spreadsheet-cleanup
description: Normalise a spreadsheet's dates, names and duplicates with an audit tab. Use with Simular Sai when this work recurs across apps or has no API.
---

# Spreadsheet cleanup to a rule

[Simular Sai overview](../../README.md) | [skills index](../README.md) | [Repository home](../../../../README.md)

> Unofficial, checked 2026-12-25. A reusable Skill text to adapt and upload under Abilities → Skills; not a Simular-published skill.

## When to use
Normalise a spreadsheet's dates, names and duplicates with an audit tab.

## Machine and trust zone
Run it on its own named cloud computer (one trust zone per machine) so accounts, files and history never mix with other work. Keep this Skill's accounts on that machine only.

## Skill instructions (adapt, then upload)
1. Copy the sheet before touching it.
2. Standardise date and name formats to the stated rule.
3. Flag duplicate keys instead of deleting.
4. Add an audit tab listing every change.
5. Leave formulas untouched unless named.

## Approval boundary
Record-changing steps pause for approval with the exact records and amounts shown; read-only steps proceed.

## Evidence and review
Unverified items are marked as such in the output; Sai queues blockers instead of guessing owners, amounts or dates. Spot-check the first three runs in Completed Tasks before trusting the cadence.

## Worked example

Illustrative scenario (invented details): a downloads folder with 300 files, three versions of the same report and no naming discipline. The job: Normalise a spreadsheet's dates, names and duplicates with an audit tab.

- **Input — Source named in the skill instructions:** "Copy the sheet before touching it" — that inbox/folder/system only, nothing adjacent.
- **Input — Machine and trust zone:** the cloud machine named for this job, with only this Skill's accounts signed in.
- **Input — Approval boundary:** record-changing or outbound steps pause in Sai Needs You with exact records shown.

Run: Simular Sai works the method in order — copy the sheet before touching it; then standardise date and name formats to the stated rule; then flag duplicate keys instead of deleting. The remaining steps (2 more) run only after that checkpoint.

Output (evidence of done): unverified items are marked as such in the output; Sai queues blockers instead of guessing owners, amounts or dates. In this scenario that arrives as a mapping table (old to new, source to destination) with counts reconciled, dated and checkable against the source in under a minute.

Boundary in play: record-changing steps pause for approval with the exact records and amounts shown; read-only steps proceed. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Add an audit tab listing every change" goes wrong in that the checking step compares against the agent's own summary instead of the source, so an early error validates itself. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of spreadsheet cleanup to a rule.
- **Failure:** Work happens on the only copy, so a bad edit cannot be undone. **Recovery:** snapshot or copy first, work on the copy, and keep the original until the result is verified; in spreadsheet cleanup to a rule specifically, compare the result with the evidence expected (unverified items are marked as such in the output; Sai queues blockers instead of guessing owners, amounts or dates) and treat any mismatch as this failure.
- **Failure:** A conversion or extraction quietly drops tables, footnotes, annotations or embedded images. **Recovery:** check the output against a fidelity list — page count, tables, images — on a sample before running the batch; for spreadsheet cleanup to a rule, re-check source named in the skill instructions against the source before re-running.

## Verification checklist

- [ ] Evidence exists and matches the brief: unverified items are marked as such in the output; Sai queues blockers instead of guessing owners, amounts or dates.
- [ ] Inputs actually used were the ones named (source named in the skill instructions; machine and trust zone; approval boundary) — nothing extra was pulled in.
- [ ] Confirm the backup/snapshot exists and can be opened before deleting or overwriting anything (for spreadsheet cleanup to a rule, against source named in the skill instructions).
- [ ] Compare counts before and after (files in, files out) and reconcile any difference by name (for spreadsheet cleanup to a rule, against source named in the skill instructions).
- [ ] Boundary held: record-changing steps pause for approval with the exact records and amounts shown; read-only steps proceed.
- [ ] Uncertain, skipped or guessed items in spreadsheet cleanup to a rule are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Originals are preserved until the transformed copy is verified; 'cleaned up' never means 'only copy destroyed' — in spreadsheet cleanup to a rule this protects unverified items are marked as such in the output; Sai queues blockers instead of guessing owners, amounts or dates.
- Deletion and overwrite are approval-gated with the exact list shown; a preview table comes before any batch change.
- Secrets, credentials and personal documents are excluded from shared folders and from anything sent for summarisation.
- Skill-specific boundary for spreadsheet cleanup to a rule: record-changing steps pause for approval with the exact records and amounts shown; read-only steps proceed.

## Capability grounding and NOT VERIFIED

This skill relies on the example workloads Simular itself names (invoices into accounting with unpaid tracking, prospect lists into a CRM, dashboard reports, status chasing, spreadsheet and document work), as documented in [Simular Sai capabilities](../../capabilities.md). The governing rule from [Simular Sai safety and privacy](../../safety-and-privacy.md) is: draft-only by default for anything outbound — sending, paying, publishing and deleting stay approval-gated in Sai Needs You, even after a routine is trusted.

NOT VERIFIED: the full one-click Tools catalogue was NOT VERIFIED from the pages checked. Confirm the relevant entitlement, limit or behaviour in your own Simular Sai account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure behaviour
If a screen, login or field does not match this Skill, stop that item, screenshot the state in VM View, and queue the exact blocker in Sai Needs You. Never improvise a recipient, amount or destination.
