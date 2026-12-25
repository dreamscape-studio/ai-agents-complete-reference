---
name: rabbit-os3-teach-weekly-report
description: Teach weekly report for rabbit OS3 — use when you want a recurring summary from local files and notes.
---

# rabbit OS3 skill — Teach weekly report

[rabbit OS3 reference](../../README.md) | [Category index](../README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../../sources.md).

## When to use

Use this skill when you want a recurring summary from local files and notes.

## Procedure

1. Define sources, sections and length once
2. Correct the first three drafts line by line
3. Freeze the format as a named skill

## Boundary

The report must mark missing sources as missing, never fill gaps from memory.

## Evidence of done

Three corrected drafts and the frozen format.

## Worked example

Illustrative scenario (invented details): a weekly dashboard assembled from three systems that never quite agree with each other. The job: You want a recurring summary from local files and notes.

- **Input — Connected computer for teach weekly report:** the work laptop only; the home desktop and any shared machine stay out of scope.
- **Input — Starting point named in the procedure:** "Define sources, sections and length once" — read-only inspection first, writes only after approval.
- **Input — Approval gate:** explicit yes per write/delete/install step; a blanket yes at the start does not cover later steps.

Run: rabbit OS3 works the method in order — define sources, sections and length once; then correct the first three drafts line by line; then freeze the format as a named skill.

Output (evidence of done): three corrected drafts and the frozen format. In this scenario that arrives as a run log: records read, created, skipped and queued, with reasons, dated and checkable against the source in under a minute.

Boundary in play: the report must mark missing sources as missing, never fill gaps from memory. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Correct the first three drafts line by line" goes wrong in that the drafting step produces fluent text with one wrong fact (name, date, amount) that reads as authoritative. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of teach weekly report.
- **Failure:** A formula or mapping error propagates silently through every row of the output. **Recovery:** validate totals and a hand-checked sample before trusting the batch; a wrong rule is worse than a wrong row; here that means pausing teach weekly report and confirming connected computer for teach weekly report with the owner before continuing.
- **Failure:** Duplicates are created because the run was repeated after an interruption. **Recovery:** make runs idempotent: check for an existing record before creating, and log what each run created; in teach weekly report specifically, compare the result with the evidence expected (three corrected drafts and the frozen format) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: three corrected drafts and the frozen format.
- [ ] Inputs actually used were the ones named (connected computer for teach weekly report; starting point named in the procedure; approval gate) — nothing extra was pulled in.
- [ ] Hand-check a sample of rows end to end, including one edge case (for teach weekly report, against connected computer for teach weekly report).
- [ ] Confirm ambiguous or failed items are queued with reasons, not dropped (for teach weekly report, against connected computer for teach weekly report).
- [ ] Boundary held: the report must mark missing sources as missing, never fill gaps from memory.
- [ ] Uncertain, skipped or guessed items in teach weekly report are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- A second check (sample or double-entry) is built in for anything that feeds money, payroll or compliance — in teach weekly report this protects three corrected drafts and the frozen format.
- Exports of personal or financial data are minimised, stored in their proper home, and never left in downloads folders.
- Record-changing steps pause for approval with the exact records and amounts shown; read-only pulls may proceed.
- Skill-specific boundary for teach weekly report: the report must mark missing sources as missing, never fill gaps from memory.

## Capability grounding and NOT VERIFIED

This skill relies on work with local files, software and terminal tools through the rabbit agent on Windows, macOS and Linux, as documented in [rabbit OS3 capabilities](../../capabilities.md). The governing rule from [rabbit OS3 safety and privacy](../../safety-and-privacy.md) is: approval gates — terminal commands, deletion/overwrite, sending, paying and widening a connected computer's access require your explicit yes.

NOT VERIFIED: usage limits are opaque (weekly and five-hour caps, no task-equivalent allowance), so cost per task cannot be predicted from the plan alone. Confirm the relevant entitlement, limit or behaviour in your own rabbit OS3 account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure mode to watch

If OS3 cannot show the evidence above, treat the task as not done: stop, preserve what exists, and re-brief with the machine, folder, approval gate and evidence named explicitly.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.
