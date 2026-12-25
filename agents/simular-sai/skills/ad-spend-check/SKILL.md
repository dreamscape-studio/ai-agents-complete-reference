---
name: ad-spend-check
description: Check ad dashboards against budget and flag anomalies. Use with Simular Sai when this work recurs across apps or has no API.
---

# Ad spend dashboard check

[Simular Sai overview](../../README.md) | [skills index](../README.md) | [Repository home](../../../../README.md)

> Unofficial, checked 2026-12-25. A reusable Skill text to adapt and upload under Abilities → Skills; not a Simular-published skill.

## When to use
Check ad dashboards against budget and flag anomalies.

## Machine and trust zone
Run it on its own named cloud computer (one trust zone per machine) so accounts, files and history never mix with other work. Keep this Skill's accounts on that machine only.

## Skill instructions (adapt, then upload)
1. Open each named ad account read-only.
2. Record spend, pacing and top campaigns.
3. Compare with budget and last period.
4. Flag overspend or zero-delivery campaigns.
5. Change no budgets or bids.

## Approval boundary
Record-changing steps pause for approval with the exact records and amounts shown; read-only steps proceed.

## Evidence and review
Unverified items are marked as such in the output; Sai queues blockers instead of guessing owners, amounts or dates. Spot-check the first three runs in Completed Tasks before trusting the cadence.

## Worked example

Illustrative scenario (invented details): a small studio closing its books on the last Friday of the month, with one disputed charge in the mix. The job: Check ad dashboards against budget and flag anomalies.

- **Input — Source named in the skill instructions:** "Open each named ad account read-only" — that inbox/folder/system only, nothing adjacent.
- **Input — Machine and trust zone:** the cloud machine named for this job, with only this Skill's accounts signed in.
- **Input — Approval boundary:** record-changing or outbound steps pause in Sai Needs You with exact records shown.

Run: Simular Sai works the method in order — open each named ad account read-only; then record spend, pacing and top campaigns; then compare with budget and last period. The remaining steps (2 more) run only after that checkpoint.

Output (evidence of done): unverified items are marked as such in the output; Sai queues blockers instead of guessing owners, amounts or dates. In this scenario that arrives as a short table of charges/entries with duplicates and exceptions flagged separately, dated and checkable against the source in under a minute.

Boundary in play: record-changing steps pause for approval with the exact records and amounts shown; read-only steps proceed. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Open each named ad account read-only" goes wrong in that the extraction step silently misses or misreads a field (a date in an attachment, a negated clause, a second page). **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of ad spend dashboard check.
- **Failure:** A payment destination or bank detail differs from the one on file. **Recovery:** treat any changed destination as a fraud signal: verify through a channel you already trust, never the message that announced the change; here that means pausing ad spend dashboard check and confirming source named in the skill instructions with the owner before continuing.
- **Failure:** A price, credit balance or ceiling quoted earlier has changed by the time the action runs. **Recovery:** re-read the current figure at action time and re-approve if it moved beyond the agreed tolerance; here that means pausing ad spend dashboard check and confirming source named in the skill instructions with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: unverified items are marked as such in the output; Sai queues blockers instead of guessing owners, amounts or dates.
- [ ] Inputs actually used were the ones named (source named in the skill instructions; machine and trust zone; approval boundary) — nothing extra was pulled in.
- [ ] Recompute at least one total by hand from its line items and compare it with the figure reported (for ad spend dashboard check, against source named in the skill instructions).
- [ ] Check the final balance or remaining credit against the ceiling you set, not against the agent's summary (for ad spend dashboard check, against source named in the skill instructions).
- [ ] Boundary held: record-changing steps pause for approval with the exact records and amounts shown; read-only steps proceed.
- [ ] Uncertain, skipped or guessed items in ad spend dashboard check are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- One ceiling counts everything — plan price, credits, top-ups and the purchase itself — so small charges cannot leak past the limit unnoticed — in ad spend dashboard check this protects unverified items are marked as such in the output; Sai queues blockers instead of guessing owners, amounts or dates.
- Money movement stays approval-gated with the exact amount, recipient and account shown; a vague 'go ahead' from earlier in the thread does not cover a new amount.
- Drafts and proposals are the default output; paying, marking paid or confirming a purchase is a separate, explicitly approved step.
- Skill-specific boundary for ad spend dashboard check: record-changing steps pause for approval with the exact records and amounts shown; read-only steps proceed.

## Capability grounding and NOT VERIFIED

This skill relies on whole-desktop GUI work — browsers, desktop apps, file systems and terminals, with software that has no API as the headline case, as documented in [Simular Sai capabilities](../../capabilities.md). The governing rule from [Simular Sai safety and privacy](../../safety-and-privacy.md) is: draft-only by default for anything outbound — sending, paying, publishing and deleting stay approval-gated in Sai Needs You, even after a routine is trusted.

NOT VERIFIED: neuro-symbolic replay savings (90% fewer tokens, ~1.5x fewer model calls) are vendor-reported and NOT independently verified here. Confirm the relevant entitlement, limit or behaviour in your own Simular Sai account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure behaviour
If a screen, login or field does not match this Skill, stop that item, screenshot the state in VM View, and queue the exact blocker in Sai Needs You. Never improvise a recipient, amount or destination.
