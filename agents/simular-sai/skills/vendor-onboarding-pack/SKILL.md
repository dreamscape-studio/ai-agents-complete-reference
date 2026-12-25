---
name: vendor-onboarding-pack
description: Assemble vendor onboarding documents and checks. Use with Simular Sai when this work recurs across apps or has no API.
---

# Vendor onboarding pack prep

[Simular Sai overview](../../README.md) | [skills index](../README.md) | [Repository home](../../../../README.md)

> Unofficial, checked 2026-12-25. A reusable Skill text to adapt and upload under Abilities → Skills; not a Simular-published skill.

## When to use
Assemble vendor onboarding documents and checks.

## Machine and trust zone
Run it on your own Windows PC via BYOD when a logged-in desktop app or local network resource is required, with sensitive apps closed first. Keep this Skill's accounts on that machine only.

## Skill instructions (adapt, then upload)
1. Collect the named documents into the vendor folder.
2. Verify each against the checklist.
3. Flag missing/expired items.
4. Draft the internal approval summary.
5. Approve no vendor.

## Approval boundary
Record-changing steps pause for approval with the exact records and amounts shown; read-only steps proceed.

## Evidence and review
Unverified items are marked as such in the output; Sai queues blockers instead of guessing owners, amounts or dates. Spot-check the first three runs in Completed Tasks before trusting the cadence.

## Worked example

Illustrative scenario (invented details): a small shop reconciling stock after a weekend of marketplace sales. The job: Assemble vendor onboarding documents and checks.

- **Input — Source named in the skill instructions:** "Collect the named documents into the vendor folder" — that inbox/folder/system only, nothing adjacent.
- **Input — Machine and trust zone:** the cloud machine named for this job, with only this Skill's accounts signed in.
- **Input — Approval boundary:** record-changing or outbound steps pause in Sai Needs You with exact records shown.

Run: Simular Sai works the method in order — collect the named documents into the vendor folder; then verify each against the checklist; then flag missing/expired items. The remaining steps (2 more) run only after that checkpoint.

Output (evidence of done): unverified items are marked as such in the output; Sai queues blockers instead of guessing owners, amounts or dates. In this scenario that arrives as an exception queue with evidence attached, separate from the clean items, dated and checkable against the source in under a minute.

Boundary in play: record-changing steps pause for approval with the exact records and amounts shown; read-only steps proceed. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Collect the named documents into the vendor folder" goes wrong in that the extraction step silently misses or misreads a field (a date in an attachment, a negated clause, a second page). **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of vendor onboarding pack prep.
- **Failure:** An exception (damaged, returned, short-shipped) is forced into the normal flow and corrupts the records. **Recovery:** queue exceptions with photos/evidence for a human decision instead of normalising them away; for vendor onboarding pack prep, re-check source named in the skill instructions against the source before re-running.
- **Failure:** A supplier changes price, pack size or bank details and the order goes through on old assumptions. **Recovery:** re-confirm price and destination at order time; changed bank details are verified out of band; in vendor onboarding pack prep specifically, compare the result with the evidence expected (unverified items are marked as such in the output; Sai queues blockers instead of guessing owners, amounts or dates) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: unverified items are marked as such in the output; Sai queues blockers instead of guessing owners, amounts or dates.
- [ ] Inputs actually used were the ones named (source named in the skill instructions; machine and trust zone; approval boundary) — nothing extra was pulled in.
- [ ] Confirm exception items are queued with evidence, not silently closed (for vendor onboarding pack prep, against source named in the skill instructions).
- [ ] Reconcile counts/totals between the systems involved and explain every difference (for vendor onboarding pack prep, against source named in the skill instructions).
- [ ] Boundary held: record-changing steps pause for approval with the exact records and amounts shown; read-only steps proceed.
- [ ] Uncertain, skipped or guessed items in vendor onboarding pack prep are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Customer personal data from orders stays in the order system; it is not copied into chats or spreadsheets unnecessarily — in vendor onboarding pack prep this protects unverified items are marked as such in the output; Sai queues blockers instead of guessing owners, amounts or dates.
- Supplier bank-detail changes are treated as a fraud signal until verified through a known channel.
- Orders, payments and published listing changes are approval-gated with totals and destinations shown.
- Skill-specific boundary for vendor onboarding pack prep: record-changing steps pause for approval with the exact records and amounts shown; read-only steps proceed.

## Capability grounding and NOT VERIFIED

This skill relies on whole-desktop GUI work — browsers, desktop apps, file systems and terminals, with software that has no API as the headline case, as documented in [Simular Sai capabilities](../../capabilities.md). The governing rule from [Simular Sai safety and privacy](../../safety-and-privacy.md) is: draft-only by default for anything outbound — sending, paying, publishing and deleting stay approval-gated in Sai Needs You, even after a routine is trusted.

NOT VERIFIED: neuro-symbolic replay savings (90% fewer tokens, ~1.5x fewer model calls) are vendor-reported and NOT independently verified here. Confirm the relevant entitlement, limit or behaviour in your own Simular Sai account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure behaviour
If a screen, login or field does not match this Skill, stop that item, screenshot the state in VM View, and queue the exact blocker in Sai Needs You. Never improvise a recipient, amount or destination.
