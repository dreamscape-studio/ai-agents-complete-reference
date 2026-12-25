---
name: payroll-input-prep
description: Prepare payroll inputs from timesheets for human approval. Use with Simular Sai when this work recurs across apps or has no API.
---

# Payroll input preparation

[Simular Sai overview](../../README.md) | [skills index](../README.md) | [Repository home](../../../../README.md)

> Unofficial, checked 2026-12-25. A reusable Skill text to adapt and upload under Abilities → Skills; not a Simular-published skill.

## When to use
Prepare payroll inputs from timesheets for human approval.

## Machine and trust zone
Run it on your own Mac via BYOD when local files or Mac-only software are involved, accepting the machine must stay awake with the Sai Agent running. Keep this Skill's accounts on that machine only.

## Skill instructions (adapt, then upload)
1. Collect timesheets from the named source.
2. Total hours per person.
3. Flag missing approvals and overtime beyond policy.
4. Stage the input file.
5. Run no payroll and pay nobody.

## Approval boundary
The first run is watched in VM View end to end; only a correct artifact earns unattended or recurring status.

## Evidence and review
The artifact must carry source links/values beside every derived figure so review is checking, not re-doing. Spot-check the first three runs in Completed Tasks before trusting the cadence.

## Worked example

Illustrative scenario (invented details): a month-end pile-up where three supplier invoices, a card charge and a renewal all land in the same week. The job: Prepare payroll inputs from timesheets for human approval.

- **Input — Source named in the skill instructions:** "Collect timesheets from the named source" — that inbox/folder/system only, nothing adjacent.
- **Input — Machine and trust zone:** the cloud machine named for this job, with only this Skill's accounts signed in.
- **Input — Approval boundary:** record-changing or outbound steps pause in Sai Needs You with exact records shown.

Run: Simular Sai works the method in order — collect timesheets from the named source; then total hours per person; then flag missing approvals and overtime beyond policy. The remaining steps (2 more) run only after that checkpoint.

Output (evidence of done): the artifact must carry source links/values beside every derived figure so review is checking, not re-doing. In this scenario that arrives as an itemised list with amounts, dates and the running total against the ceiling, dated and checkable against the source in under a minute.

Boundary in play: the first run is watched in VM View end to end; only a correct artifact earns unattended or recurring status. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Collect timesheets from the named source" goes wrong in that the extraction step silently misses or misreads a field (a date in an attachment, a negated clause, a second page). **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of payroll input preparation.
- **Failure:** A duplicate of an already-recorded charge is entered again under a slightly different description. **Recovery:** search by amount plus date before creating anything new; if a near-match exists, link to it and ask; for payroll input preparation, re-check source named in the skill instructions against the source before re-running.
- **Failure:** A price, credit balance or ceiling quoted earlier has changed by the time the action runs. **Recovery:** re-read the current figure at action time and re-approve if it moved beyond the agreed tolerance; here that means pausing payroll input preparation and confirming source named in the skill instructions with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: the artifact must carry source links/values beside every derived figure so review is checking, not re-doing.
- [ ] Inputs actually used were the ones named (source named in the skill instructions; machine and trust zone; approval boundary) — nothing extra was pulled in.
- [ ] Check the final balance or remaining credit against the ceiling you set, not against the agent's summary (for payroll input preparation, against source named in the skill instructions).
- [ ] Confirm no duplicate exists by searching the ledger/account for the same amount within seven days (for payroll input preparation, against source named in the skill instructions).
- [ ] Boundary held: the first run is watched in VM View end to end; only a correct artifact earns unattended or recurring status.
- [ ] Uncertain, skipped or guessed items in payroll input preparation are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Drafts and proposals are the default output; paying, marking paid or confirming a purchase is a separate, explicitly approved step — in payroll input preparation this protects the artifact must carry source links/values beside every derived figure so review is checking, not re-doing.
- One ceiling counts everything — plan price, credits, top-ups and the purchase itself — so small charges cannot leak past the limit unnoticed.
- Money movement stays approval-gated with the exact amount, recipient and account shown; a vague 'go ahead' from earlier in the thread does not cover a new amount.
- Skill-specific boundary for payroll input preparation: the first run is watched in VM View end to end; only a correct artifact earns unattended or recurring status.

## Capability grounding and NOT VERIFIED

This skill relies on whole-desktop GUI work — browsers, desktop apps, file systems and terminals, with software that has no API as the headline case, as documented in [Simular Sai capabilities](../../capabilities.md). The governing rule from [Simular Sai safety and privacy](../../safety-and-privacy.md) is: regulated data needs Enterprise terms, a DPA and retention answers first — marketing claims are not compliance evidence (NOT VERIFIED for lower plans).

NOT VERIFIED: neuro-symbolic replay savings (90% fewer tokens, ~1.5x fewer model calls) are vendor-reported and NOT independently verified here. Confirm the relevant entitlement, limit or behaviour in your own Simular Sai account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure behaviour
If a screen, login or field does not match this Skill, stop that item, screenshot the state in VM View, and queue the exact blocker in Sai Needs You. Never improvise a recipient, amount or destination.
