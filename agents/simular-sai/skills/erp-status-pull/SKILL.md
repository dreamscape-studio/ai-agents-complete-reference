---
name: erp-status-pull
description: Extract order/inventory status from an ERP interface into a report. Use with Simular Sai when this work recurs across apps or has no API.
---

# ERP status pull

[Simular Sai overview](../../README.md) | [skills index](../README.md) | [Repository home](../../../../README.md)

> Unofficial, checked 2026-12-25. A reusable Skill text to adapt and upload under Abilities → Skills; not a Simular-published skill.

## When to use
Extract order/inventory status from an ERP interface into a report.

## Machine and trust zone
Run it on your own Windows PC via BYOD when a logged-in desktop app or local network resource is required, with sensitive apps closed first. Keep this Skill's accounts on that machine only.

## Skill instructions (adapt, then upload)
1. Navigate the ERP's named screens.
2. Filter to the stated date/status range.
3. Transcribe or export the fields listed.
4. Reconcile row counts against the ERP total.
5. Flag mismatches rather than adjusting numbers.

## Approval boundary
The first run is watched in VM View end to end; only a correct artifact earns unattended or recurring status.

## Evidence and review
The artifact must carry source links/values beside every derived figure so review is checking, not re-doing. Spot-check the first three runs in Completed Tasks before trusting the cadence.

## Worked example

Illustrative scenario (invented details): a weekly dashboard assembled from three systems that never quite agree with each other. The job: Extract order/inventory status from an ERP interface into a report.

- **Input — Source named in the skill instructions:** "Navigate the ERP's named screens" — that inbox/folder/system only, nothing adjacent.
- **Input — Machine and trust zone:** the cloud machine named for this job, with only this Skill's accounts signed in.
- **Input — Approval boundary:** record-changing or outbound steps pause in Sai Needs You with exact records shown.

Run: Simular Sai works the method in order — navigate the ERP's named screens; then filter to the stated date/status range; then transcribe or export the fields listed. The remaining steps (2 more) run only after that checkpoint.

Output (evidence of done): the artifact must carry source links/values beside every derived figure so review is checking, not re-doing. In this scenario that arrives as a run log: records read, created, skipped and queued, with reasons, dated and checkable against the source in under a minute.

Boundary in play: the first run is watched in VM View end to end; only a correct artifact earns unattended or recurring status. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Filter to the stated date/status range" goes wrong in that the ranking step buries the one item that mattered because its signal was phrased differently from the rest. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of erp status pull.
- **Failure:** A formula or mapping error propagates silently through every row of the output. **Recovery:** validate totals and a hand-checked sample before trusting the batch; a wrong rule is worse than a wrong row; here that means pausing erp status pull and confirming source named in the skill instructions with the owner before continuing.
- **Failure:** Duplicates are created because the run was repeated after an interruption. **Recovery:** make runs idempotent: check for an existing record before creating, and log what each run created; here that means pausing erp status pull and confirming source named in the skill instructions with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: the artifact must carry source links/values beside every derived figure so review is checking, not re-doing.
- [ ] Inputs actually used were the ones named (source named in the skill instructions; machine and trust zone; approval boundary) — nothing extra was pulled in.
- [ ] Reconcile record counts and control totals between source and destination (for erp status pull, against source named in the skill instructions).
- [ ] Hand-check a sample of rows end to end, including one edge case (for erp status pull, against source named in the skill instructions).
- [ ] Boundary held: the first run is watched in VM View end to end; only a correct artifact earns unattended or recurring status.
- [ ] Uncertain, skipped or guessed items in erp status pull are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Exports of personal or financial data are minimised, stored in their proper home, and never left in downloads folders — in erp status pull this protects the artifact must carry source links/values beside every derived figure so review is checking, not re-doing.
- A second check (sample or double-entry) is built in for anything that feeds money, payroll or compliance.
- Record-changing steps pause for approval with the exact records and amounts shown; read-only pulls may proceed.
- Skill-specific boundary for erp status pull: the first run is watched in VM View end to end; only a correct artifact earns unattended or recurring status.

## Capability grounding and NOT VERIFIED

Documented basis: the example workloads Simular itself names (invoices into accounting with unpaid tracking, prospect lists into a CRM, dashboard reports, status chasing, spreadsheet and document work) (see [Simular Sai capabilities](../../capabilities.md)), bounded by this rule in [Simular Sai safety and privacy](../../safety-and-privacy.md): draft-only by default for anything outbound — sending, paying, publishing and deleting stay approval-gated in Sai Needs You, even after a routine is trusted.

NOT VERIFIED: neuro-symbolic replay savings (90% fewer tokens, ~1.5x fewer model calls) are vendor-reported and NOT independently verified here. Confirm the relevant entitlement, limit or behaviour in your own Simular Sai account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure behaviour
If a screen, login or field does not match this Skill, stop that item, screenshot the state in VM View, and queue the exact blocker in Sai Needs You. Never improvise a recipient, amount or destination.
