---
name: expense-receipt-filing
description: File receipts and stage expense entries with totals. Use with Simular Sai when this work recurs across apps or has no API.
---

# Expense receipt filing

[Simular Sai overview](../../README.md) | [skills index](../README.md) | [Repository home](../../../../README.md)

> Unofficial, checked 2026-12-25. A reusable Skill text to adapt and upload under Abilities → Skills; not a Simular-published skill.

## When to use
File receipts and stage expense entries with totals.

## Machine and trust zone
Run it on a dedicated cloud Windows computer, so the run continues with your laptop closed and its sessions stay isolated from your personal desktop. Keep this Skill's accounts on that machine only.

## Skill instructions (adapt, then upload)
1. Collect receipts from the named folder/inbox.
2. Extract vendor, date, amount and category.
3. Stage entries in the expense tool as drafts.
4. Flag missing receipts over the threshold.
5. Submit nothing.

## Approval boundary
Anything that leaves the machine (message, payment, post, file share) is draft-only until approved in the app or by iMessage/SMS/Telegram.

## Evidence and review
Every changed record appears in a change list (before, after, source) attached to the task. Spot-check the first three runs in Completed Tasks before trusting the cadence.

## Worked example

Illustrative scenario (invented details): a small studio closing its books on the last Friday of the month, with one disputed charge in the mix. The job: File receipts and stage expense entries with totals.

- **Input — Source named in the skill instructions:** "Collect receipts from the named folder/inbox" — that inbox/folder/system only, nothing adjacent.
- **Input — Machine and trust zone:** the cloud machine named for this job, with only this Skill's accounts signed in.
- **Input — Approval boundary:** record-changing or outbound steps pause in Sai Needs You with exact records shown.

Run: Simular Sai works the method in order — collect receipts from the named folder/inbox; then extract vendor, date, amount and category; then stage entries in the expense tool as drafts. The remaining steps (2 more) run only after that checkpoint.

Output (evidence of done): every changed record appears in a change list (before, after, source) attached to the task. In this scenario that arrives as a short table of charges/entries with duplicates and exceptions flagged separately, dated and checkable against the source in under a minute.

Boundary in play: anything that leaves the machine (message, payment, post, file share) is draft-only until approved in the app or by iMessage/SMS/Telegram. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Collect receipts from the named folder/inbox" goes wrong in that the extraction step silently misses or misreads a field (a date in an attachment, a negated clause, a second page). **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of expense receipt filing.
- **Failure:** A total is accepted even though the line items sum to a different amount (tax or a discount applied twice). **Recovery:** stop that item, show both figures side by side, and queue it for a human decision instead of forcing a match; in expense receipt filing specifically, compare the result with the evidence expected (every changed record appears in a change list (before, after, source) attached to the task) and treat any mismatch as this failure.
- **Failure:** A price, credit balance or ceiling quoted earlier has changed by the time the action runs. **Recovery:** re-read the current figure at action time and re-approve if it moved beyond the agreed tolerance; for expense receipt filing, re-check source named in the skill instructions against the source before re-running.

## Verification checklist

- [ ] Evidence exists and matches the brief: every changed record appears in a change list (before, after, source) attached to the task.
- [ ] Inputs actually used were the ones named (source named in the skill instructions; machine and trust zone; approval boundary) — nothing extra was pulled in.
- [ ] Recompute at least one total by hand from its line items and compare it with the figure reported (for expense receipt filing, against source named in the skill instructions).
- [ ] Check the final balance or remaining credit against the ceiling you set, not against the agent's summary (for expense receipt filing, against source named in the skill instructions).
- [ ] Boundary held: anything that leaves the machine (message, payment, post, file share) is draft-only until approved in the app or by iMessage/SMS/Telegram.
- [ ] Uncertain, skipped or guessed items in expense receipt filing are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- One ceiling counts everything — plan price, credits, top-ups and the purchase itself — so small charges cannot leak past the limit unnoticed — in expense receipt filing this protects every changed record appears in a change list (before, after, source) attached to the task.
- Drafts and proposals are the default output; paying, marking paid or confirming a purchase is a separate, explicitly approved step.
- Money movement stays approval-gated with the exact amount, recipient and account shown; a vague 'go ahead' from earlier in the thread does not cover a new amount.
- Skill-specific boundary for expense receipt filing: anything that leaves the machine (message, payment, post, file share) is draft-only until approved in the app or by iMessage/SMS/Telegram.

## Capability grounding and NOT VERIFIED

Grounding: [Simular Sai capabilities](../../capabilities.md) documents whole-desktop GUI work — browsers, desktop apps, file systems and terminals, with software that has no API as the headline case; [Simular Sai safety and privacy](../../safety-and-privacy.md) sets this boundary: draft-only by default for anything outbound — sending, paying, publishing and deleting stay approval-gated in Sai Needs You, even after a routine is trusted. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: neuro-symbolic replay savings (90% fewer tokens, ~1.5x fewer model calls) are vendor-reported and NOT independently verified here. Confirm the relevant entitlement, limit or behaviour in your own Simular Sai account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure behaviour
If a screen, login or field does not match this Skill, stop that item, screenshot the state in VM View, and queue the exact blocker in Sai Needs You. Never improvise a recipient, amount or destination.
