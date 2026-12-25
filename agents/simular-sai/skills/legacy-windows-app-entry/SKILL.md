---
name: legacy-windows-app-entry
description: Enter records into a legacy desktop app with no API or export. Use with Simular Sai when this work recurs across apps or has no API.
---

# Legacy Windows app data entry

[Simular Sai overview](../../README.md) | [skills index](../README.md) | [Repository home](../../../../README.md)

> Unofficial, checked 2026-12-25. A reusable Skill text to adapt and upload under Abilities → Skills; not a Simular-published skill.

## When to use
Enter records into a legacy desktop app with no API or export.

## Machine and trust zone
Run it on your own Mac via BYOD when local files or Mac-only software are involved, accepting the machine must stay awake with the Sai Agent running. Keep this Skill's accounts on that machine only.

## Skill instructions (adapt, then upload)
1. Open the named app on the Windows machine.
2. Enter records field by field from the source file.
3. Verify each saved record by reopening it.
4. Log record IDs created.
5. Stop and queue on any validation error instead of forcing values.

## Approval boundary
Record-changing steps pause for approval with the exact records and amounts shown; read-only steps proceed.

## Evidence and review
Unverified items are marked as such in the output; Sai queues blockers instead of guessing owners, amounts or dates. Spot-check the first three runs in Completed Tasks before trusting the cadence.

## Worked example

Illustrative scenario (invented details): two hundred form submissions that must land in a legacy system with no import function. The job: Enter records into a legacy desktop app with no API or export.

- **Input — Source named in the skill instructions:** "Open the named app on the Windows machine" — that inbox/folder/system only, nothing adjacent.
- **Input — Machine and trust zone:** the cloud machine named for this job, with only this Skill's accounts signed in.
- **Input — Approval boundary:** record-changing or outbound steps pause in Sai Needs You with exact records shown.

Run: Simular Sai works the method in order — open the named app on the Windows machine; then enter records field by field from the source file; then verify each saved record by reopening it. The remaining steps (2 more) run only after that checkpoint.

Output (evidence of done): unverified items are marked as such in the output; Sai queues blockers instead of guessing owners, amounts or dates. In this scenario that arrives as control totals plus a hand-checked sample, with ambiguous records queued, dated and checkable against the source in under a minute.

Boundary in play: record-changing steps pause for approval with the exact records and amounts shown; read-only steps proceed. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Verify each saved record by reopening it" goes wrong in that the checking step compares against the agent's own summary instead of the source, so an early error validates itself. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of legacy windows app data entry.
- **Failure:** Records are matched on a fuzzy key and two different entities merge into one. **Recovery:** match on stable identifiers, queue ambiguous matches, and never merge on name similarity alone; in legacy windows app data entry specifically, compare the result with the evidence expected (unverified items are marked as such in the output; Sai queues blockers instead of guessing owners, amounts or dates) and treat any mismatch as this failure.
- **Failure:** A formula or mapping error propagates silently through every row of the output. **Recovery:** validate totals and a hand-checked sample before trusting the batch; a wrong rule is worse than a wrong row; for legacy windows app data entry, re-check source named in the skill instructions against the source before re-running.

## Verification checklist

- [ ] Evidence exists and matches the brief: unverified items are marked as such in the output; Sai queues blockers instead of guessing owners, amounts or dates.
- [ ] Inputs actually used were the ones named (source named in the skill instructions; machine and trust zone; approval boundary) — nothing extra was pulled in.
- [ ] Reconcile record counts and control totals between source and destination (for legacy windows app data entry, against source named in the skill instructions).
- [ ] Confirm ambiguous or failed items are queued with reasons, not dropped (for legacy windows app data entry, against source named in the skill instructions).
- [ ] Boundary held: record-changing steps pause for approval with the exact records and amounts shown; read-only steps proceed.
- [ ] Uncertain, skipped or guessed items in legacy windows app data entry are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Record-changing steps pause for approval with the exact records and amounts shown; read-only pulls may proceed — in legacy windows app data entry this protects unverified items are marked as such in the output; Sai queues blockers instead of guessing owners, amounts or dates.
- Exports of personal or financial data are minimised, stored in their proper home, and never left in downloads folders.
- A second check (sample or double-entry) is built in for anything that feeds money, payroll or compliance.

## Capability grounding and NOT VERIFIED

This skill relies on the developer surface of Sai API, Python/TypeScript SDKs and the @simular-ai/sai-mcp MCP server, as documented in [Simular Sai capabilities](../../capabilities.md). The governing rule from [Simular Sai safety and privacy](../../safety-and-privacy.md) is: never put passwords, API keys or one-time codes in prompts, Skills or Library files; sign-in steps belong behind approval.

NOT VERIFIED: neuro-symbolic replay savings (90% fewer tokens, ~1.5x fewer model calls) are vendor-reported and NOT independently verified here. Confirm the relevant entitlement, limit or behaviour in your own Simular Sai account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure behaviour
If a screen, login or field does not match this Skill, stop that item, screenshot the state in VM View, and queue the exact blocker in Sai Needs You. Never improvise a recipient, amount or destination.
