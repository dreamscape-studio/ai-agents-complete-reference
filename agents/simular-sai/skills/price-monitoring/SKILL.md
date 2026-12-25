---
name: price-monitoring
description: Track prices/availability across supplier or retail portals. Use with Simular Sai when this work recurs across apps or has no API.
---

# Price monitoring across portals

[Simular Sai overview](../../README.md) | [skills index](../README.md) | [Repository home](../../../../README.md)

> Unofficial, checked 2026-12-25. A reusable Skill text to adapt and upload under Abilities → Skills; not a Simular-published skill.

## When to use
Track prices/availability across supplier or retail portals.

## Machine and trust zone
Run it on a dedicated cloud Windows computer, so the run continues with your laptop closed and its sessions stay isolated from your personal desktop. Keep this Skill's accounts on that machine only.

## Skill instructions (adapt, then upload)
1. Open each named portal listing.
2. Record price, availability and timestamp.
3. Compare with the previous run.
4. Flag moves beyond the threshold.
5. Note login walls or CAPTCHAs as blockers instead of bypassing them.

## Approval boundary
Reading and drafting may run unattended; sending, paying, deleting, publishing and sign-ins stop in Sai Needs You for a human decision.

## Evidence and review
Completed Tasks Summary must reconcile with Artifacts and History; any silent retry or skipped item is reported, not buried. Spot-check the first three runs in Completed Tasks before trusting the cadence.

## Worked example

Illustrative scenario (invented details): a month-end pile-up where three supplier invoices, a card charge and a renewal all land in the same week. The job: Track prices/availability across supplier or retail portals.

- **Input — Source named in the skill instructions:** "Open each named portal listing" — that inbox/folder/system only, nothing adjacent.
- **Input — Machine and trust zone:** the cloud machine named for this job, with only this Skill's accounts signed in.
- **Input — Approval boundary:** record-changing or outbound steps pause in Sai Needs You with exact records shown.

Run: Simular Sai works the method in order — open each named portal listing; then record price, availability and timestamp; then compare with the previous run. The remaining steps (2 more) run only after that checkpoint.

Output (evidence of done): completed Tasks Summary must reconcile with Artifacts and History; any silent retry or skipped item is reported, not buried. In this scenario that arrives as a short table of charges/entries with duplicates and exceptions flagged separately, dated and checkable against the source in under a minute.

Boundary in play: reading and drafting may run unattended; sending, paying, deleting, publishing and sign-ins stop in Sai Needs You for a human decision. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Compare with the previous run" goes wrong in that the checking step compares against the agent's own summary instead of the source, so an early error validates itself. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of price monitoring across portals.
- **Failure:** A total is accepted even though the line items sum to a different amount (tax or a discount applied twice). **Recovery:** stop that item, show both figures side by side, and queue it for a human decision instead of forcing a match; for price monitoring across portals, re-check source named in the skill instructions against the source before re-running.
- **Failure:** A payment destination or bank detail differs from the one on file. **Recovery:** treat any changed destination as a fraud signal: verify through a channel you already trust, never the message that announced the change; here that means pausing price monitoring across portals and confirming source named in the skill instructions with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: completed Tasks Summary must reconcile with Artifacts and History; any silent retry or skipped item is reported, not buried.
- [ ] Inputs actually used were the ones named (source named in the skill instructions; machine and trust zone; approval boundary) — nothing extra was pulled in.
- [ ] Confirm no duplicate exists by searching the ledger/account for the same amount within seven days (for price monitoring across portals, against source named in the skill instructions).
- [ ] Check the final balance or remaining credit against the ceiling you set, not against the agent's summary (for price monitoring across portals, against source named in the skill instructions).
- [ ] Boundary held: reading and drafting may run unattended; sending, paying, deleting, publishing and sign-ins stop in Sai Needs You for a human decision.
- [ ] Uncertain, skipped or guessed items in price monitoring across portals are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- One ceiling counts everything — plan price, credits, top-ups and the purchase itself — so small charges cannot leak past the limit unnoticed — in price monitoring across portals this protects completed Tasks Summary must reconcile with Artifacts and History; any silent retry or skipped item is reported, not buried.
- Money movement stays approval-gated with the exact amount, recipient and account shown; a vague 'go ahead' from earlier in the thread does not cover a new amount.
- Drafts and proposals are the default output; paying, marking paid or confirming a purchase is a separate, explicitly approved step.
- Skill-specific boundary for price monitoring across portals: reading and drafting may run unattended; sending, paying, deleting, publishing and sign-ins stop in Sai Needs You for a human decision.

## Capability grounding and NOT VERIFIED

Documented basis: whole-desktop GUI work — browsers, desktop apps, file systems and terminals, with software that has no API as the headline case (see [Simular Sai capabilities](../../capabilities.md)), bounded by this rule in [Simular Sai safety and privacy](../../safety-and-privacy.md): draft-only by default for anything outbound — sending, paying, publishing and deleting stay approval-gated in Sai Needs You, even after a routine is trusted.

NOT VERIFIED: neuro-symbolic replay savings (90% fewer tokens, ~1.5x fewer model calls) are vendor-reported and NOT independently verified here. Confirm the relevant entitlement, limit or behaviour in your own Simular Sai account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure behaviour
If a screen, login or field does not match this Skill, stop that item, screenshot the state in VM View, and queue the exact blocker in Sai Needs You. Never improvise a recipient, amount or destination.
