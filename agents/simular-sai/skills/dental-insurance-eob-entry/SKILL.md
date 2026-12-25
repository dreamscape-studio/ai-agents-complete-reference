---
name: dental-insurance-eob-entry
description: Prepare insurance explanation-of-benefits data for entry. Use with Simular Sai when this work recurs across apps or has no API.
---

# Dental EOB entry prep

[Simular Sai overview](../../README.md) | [skills index](../README.md) | [Repository home](../../../../README.md)

> Unofficial, checked 2026-12-25. A reusable Skill text to adapt and upload under Abilities → Skills; not a Simular-published skill.

## When to use
Prepare insurance explanation-of-benefits data for entry.

## Machine and trust zone
Run it on a cloud Linux computer if every app in the chain has a Linux/browser path, otherwise cloud Windows — decide from the app list, not habit. Keep this Skill's accounts on that machine only.

## Skill instructions (adapt, then upload)
1. Open each EOB document.
2. Extract patient, procedure, allowed and paid amounts.
3. Stage entries as drafts in the practice system.
4. Queue mismatches against claims.
5. Submit nothing to payers.

## Approval boundary
Anything that leaves the machine (message, payment, post, file share) is draft-only until approved in the app or by iMessage/SMS/Telegram.

## Evidence and review
Every changed record appears in a change list (before, after, source) attached to the task. Spot-check the first three runs in Completed Tasks before trusting the cadence.

## Worked example

Illustrative scenario (invented details): tracking grant and filing deadlines that carry real penalties if missed. The job: Prepare insurance explanation-of-benefits data for entry.

- **Input — Source named in the skill instructions:** "Open each EOB document" — that inbox/folder/system only, nothing adjacent.
- **Input — Machine and trust zone:** the cloud machine named for this job, with only this Skill's accounts signed in.
- **Input — Approval boundary:** record-changing or outbound steps pause in Sai Needs You with exact records shown.

Run: Simular Sai works the method in order — open each EOB document; then extract patient, procedure, allowed and paid amounts; then stage entries as drafts in the practice system. The remaining steps (2 more) run only after that checkpoint.

Output (evidence of done): every changed record appears in a change list (before, after, source) attached to the task. In this scenario that arrives as a register with each date/term quoted from its clause, dated and checkable against the source in under a minute.

Boundary in play: anything that leaves the machine (message, payment, post, file share) is draft-only until approved in the app or by iMessage/SMS/Telegram. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Extract patient, procedure, allowed and paid amounts" goes wrong in that the extraction step silently misses or misreads a field (a date in an attachment, a negated clause, a second page). **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of dental eob entry prep.
- **Failure:** An extracted date is the signature date, not the renewal/notice date the register needs. **Recovery:** define each field precisely, quote the clause it came from, and flag ambiguous clauses instead of guessing; for dental eob entry prep, re-check source named in the skill instructions against the source before re-running.
- **Failure:** A summary of terms omits a clause that changes cost or liability. **Recovery:** require clause-level citations for anything decision-bearing and have a human read those clauses; in dental eob entry prep specifically, compare the result with the evidence expected (every changed record appears in a change list (before, after, source) attached to the task) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: every changed record appears in a change list (before, after, source) attached to the task.
- [ ] Inputs actually used were the ones named (source named in the skill instructions; machine and trust zone; approval boundary) — nothing extra was pulled in.
- [ ] Verify the register covers every document in the folder, by count (for dental eob entry prep, against source named in the skill instructions).
- [ ] Check three extracted fields against the quoted clauses in the originals (for dental eob entry prep, against source named in the skill instructions).
- [ ] Boundary held: anything that leaves the machine (message, payment, post, file share) is draft-only until approved in the app or by iMessage/SMS/Telegram.
- [ ] Uncertain, skipped or guessed items in dental eob entry prep are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- This is document handling and tracking, not legal advice; signing, terminating or disputing stays with qualified humans — in dental eob entry prep this protects every changed record appears in a change list (before, after, source) attached to the task.
- Deadline systems have a human owner and a backup reminder outside the agent.
- Contracts and regulated documents stay in their restricted home; extracts shared onwards are minimised and redacted.
- Skill-specific boundary for dental eob entry prep: anything that leaves the machine (message, payment, post, file share) is draft-only until approved in the app or by iMessage/SMS/Telegram.

## Capability grounding and NOT VERIFIED

Grounding: [Simular Sai capabilities](../../capabilities.md) documents whole-desktop GUI work — browsers, desktop apps, file systems and terminals, with software that has no API as the headline case; [Simular Sai safety and privacy](../../safety-and-privacy.md) sets this boundary: regulated data needs Enterprise terms, a DPA and retention answers first — marketing claims are not compliance evidence (NOT VERIFIED for lower plans). Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: enterprise SSO/RBAC/SOC 2 claims, retention periods and subprocessors were NOT VERIFIED in this pass. Confirm the relevant entitlement, limit or behaviour in your own Simular Sai account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure behaviour
If a screen, login or field does not match this Skill, stop that item, screenshot the state in VM View, and queue the exact blocker in Sai Needs You. Never improvise a recipient, amount or destination.
