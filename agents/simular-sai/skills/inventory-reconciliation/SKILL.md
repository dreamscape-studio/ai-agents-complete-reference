---
name: inventory-reconciliation
description: Reconcile stock counts between systems and flag variances. Use with Simular Sai when this work recurs across apps or has no API.
---

# Inventory reconciliation prep

[Simular Sai overview](../../README.md) | [skills index](../README.md) | [Repository home](../../../../README.md)

> Unofficial, checked 2026-12-25. A reusable Skill text to adapt and upload under Abilities → Skills; not a Simular-published skill.

## When to use
Reconcile stock counts between systems and flag variances.

## Machine and trust zone
Run it on your own Mac via BYOD when local files or Mac-only software are involved, accepting the machine must stay awake with the Sai Agent running. Keep this Skill's accounts on that machine only.

## Skill instructions (adapt, then upload)
1. Pull quantities from both named systems.
2. Match by SKU.
3. List variances beyond tolerance with values.
4. Propose adjustment entries as drafts.
5. Post no adjustments.

## Approval boundary
Anything that leaves the machine (message, payment, post, file share) is draft-only until approved in the app or by iMessage/SMS/Telegram.

## Evidence and review
Every changed record appears in a change list (before, after, source) attached to the task. Spot-check the first three runs in Completed Tasks before trusting the cadence.

## Worked example

Illustrative scenario (invented details): a small shop reconciling stock after a weekend of marketplace sales. The job: Reconcile stock counts between systems and flag variances.

- **Input — Source named in the skill instructions:** "Pull quantities from both named systems" — that inbox/folder/system only, nothing adjacent.
- **Input — Machine and trust zone:** the cloud machine named for this job, with only this Skill's accounts signed in.
- **Input — Approval boundary:** record-changing or outbound steps pause in Sai Needs You with exact records shown.

Run: Simular Sai works the method in order — pull quantities from both named systems; then match by SKU; then list variances beyond tolerance with values. The remaining steps (2 more) run only after that checkpoint.

Output (evidence of done): every changed record appears in a change list (before, after, source) attached to the task. In this scenario that arrives as a reconciliation between systems with every difference explained by name, dated and checkable against the source in under a minute.

Boundary in play: anything that leaves the machine (message, payment, post, file share) is draft-only until approved in the app or by iMessage/SMS/Telegram. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Pull quantities from both named systems" goes wrong in that the extraction step silently misses or misreads a field (a date in an attachment, a negated clause, a second page). **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of inventory reconciliation prep.
- **Failure:** A supplier changes price, pack size or bank details and the order goes through on old assumptions. **Recovery:** re-confirm price and destination at order time; changed bank details are verified out of band; for inventory reconciliation prep, re-check source named in the skill instructions against the source before re-running.
- **Failure:** A listing edit introduces a wrong price, variant or claim that customers then rely on. **Recovery:** preview listing changes as a diff and approve price/claim changes explicitly before publishing; for inventory reconciliation prep, re-check source named in the skill instructions against the source before re-running.

## Verification checklist

- [ ] Evidence exists and matches the brief: every changed record appears in a change list (before, after, source) attached to the task.
- [ ] Inputs actually used were the ones named (source named in the skill instructions; machine and trust zone; approval boundary) — nothing extra was pulled in.
- [ ] Open one changed listing/order as a customer would see it (for inventory reconciliation prep, against source named in the skill instructions).
- [ ] Confirm exception items are queued with evidence, not silently closed (for inventory reconciliation prep, against source named in the skill instructions).
- [ ] Boundary held: anything that leaves the machine (message, payment, post, file share) is draft-only until approved in the app or by iMessage/SMS/Telegram.
- [ ] Uncertain, skipped or guessed items in inventory reconciliation prep are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Customer personal data from orders stays in the order system; it is not copied into chats or spreadsheets unnecessarily — in inventory reconciliation prep this protects every changed record appears in a change list (before, after, source) attached to the task.
- Supplier bank-detail changes are treated as a fraud signal until verified through a known channel.
- Orders, payments and published listing changes are approval-gated with totals and destinations shown.
- Skill-specific boundary for inventory reconciliation prep: anything that leaves the machine (message, payment, post, file share) is draft-only until approved in the app or by iMessage/SMS/Telegram.

## Capability grounding and NOT VERIFIED

Grounding: [Simular Sai capabilities](../../capabilities.md) documents whole-desktop GUI work — browsers, desktop apps, file systems and terminals, with software that has no API as the headline case; [Simular Sai safety and privacy](../../safety-and-privacy.md) sets this boundary: draft-only by default for anything outbound — sending, paying, publishing and deleting stay approval-gated in Sai Needs You, even after a routine is trusted. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: the full one-click Tools catalogue was NOT VERIFIED from the pages checked. Confirm the relevant entitlement, limit or behaviour in your own Simular Sai account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure behaviour
If a screen, login or field does not match this Skill, stop that item, screenshot the state in VM View, and queue the exact blocker in Sai Needs You. Never improvise a recipient, amount or destination.
