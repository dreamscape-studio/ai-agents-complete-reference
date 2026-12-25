---
name: prospect-list-enrichment
description: Build and enrich a prospect list from sales tools into a CRM/spreadsheet. Use with Simular Sai when this work recurs across apps or has no API.
---

# Prospect list enrichment

[Simular Sai overview](../../README.md) | [skills index](../README.md) | [Repository home](../../../../README.md)

> Unofficial, checked 2026-12-25. A reusable Skill text to adapt and upload under Abilities → Skills; not a Simular-published skill.

## When to use
Build and enrich a prospect list from sales tools into a CRM/spreadsheet.

## Machine and trust zone
Run it on its own named cloud computer (one trust zone per machine) so accounts, files and history never mix with other work. Keep this Skill's accounts on that machine only.

## Skill instructions (adapt, then upload)
1. Apply the stated firmographic criteria exactly.
2. Record the named fields per company.
3. Deduplicate against existing rows by domain.
4. Mark unverifiable fields.
5. Draft outreach angles in a separate column.
6. Never send outreach.

## Approval boundary
Anything that leaves the machine (message, payment, post, file share) is draft-only until approved in the app or by iMessage/SMS/Telegram.

## Evidence and review
Every changed record appears in a change list (before, after, source) attached to the task. Spot-check the first three runs in Completed Tasks before trusting the cadence.

## Worked example

Illustrative scenario (invented details): building a shortlist of twenty prospects with contact routes, from public sources only. The job: Build and enrich a prospect list from sales tools into a CRM/spreadsheet.

- **Input — Source named in the skill instructions:** "Apply the stated firmographic criteria exactly" — that inbox/folder/system only, nothing adjacent.
- **Input — Machine and trust zone:** the cloud machine named for this job, with only this Skill's accounts signed in.
- **Input — Approval boundary:** record-changing or outbound steps pause in Sai Needs You with exact records shown.

Run: Simular Sai works the method in order — apply the stated firmographic criteria exactly; then record the named fields per company; then deduplicate against existing rows by domain. The remaining steps (3 more) run only after that checkpoint.

Output (evidence of done): every changed record appears in a change list (before, after, source) attached to the task. In this scenario that arrives as a shortlist table showing how each entry meets the stated criteria, dated and checkable against the source in under a minute.

Boundary in play: anything that leaves the machine (message, payment, post, file share) is draft-only until approved in the app or by iMessage/SMS/Telegram. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Draft outreach angles in a separate column" goes wrong in that the drafting step produces fluent text with one wrong fact (name, date, amount) that reads as authoritative. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of prospect list enrichment.
- **Failure:** Stale or undated sources are presented as current facts. **Recovery:** require a source and date beside every claim, and treat undated pages as background, not evidence; here that means pausing prospect list enrichment and confirming source named in the skill instructions with the owner before continuing.
- **Failure:** A change alert fires on cosmetic page edits while the meaningful change is missed. **Recovery:** define what counts as a change (price, terms, availability) and diff against that, not the whole page; in prospect list enrichment specifically, compare the result with the evidence expected (every changed record appears in a change list (before, after, source) attached to the task) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: every changed record appears in a change list (before, after, source) attached to the task.
- [ ] Inputs actually used were the ones named (source named in the skill instructions; machine and trust zone; approval boundary) — nothing extra was pulled in.
- [ ] Confirm every list entry meets the inclusion criteria you set (for prospect list enrichment, against source named in the skill instructions).
- [ ] Open two or three cited sources yourself and confirm they say what the summary claims (for prospect list enrichment, against source named in the skill instructions).
- [ ] Boundary held: anything that leaves the machine (message, payment, post, file share) is draft-only until approved in the app or by iMessage/SMS/Telegram.
- [ ] Uncertain, skipped or guessed items in prospect list enrichment are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Public sources only, within their terms; no scraping behind logins or evading access controls — in prospect list enrichment this protects every changed record appears in a change list (before, after, source) attached to the task.
- Findings about competitors are reported as observed facts with dates, not as claims about their intentions.
- Outreach based on research is drafted for approval, never sent automatically to a researched list.
- Skill-specific boundary for prospect list enrichment: anything that leaves the machine (message, payment, post, file share) is draft-only until approved in the app or by iMessage/SMS/Telegram.

## Capability grounding and NOT VERIFIED

Documented basis: the example workloads Simular itself names (invoices into accounting with unpaid tracking, prospect lists into a CRM, dashboard reports, status chasing, spreadsheet and document work) (see [Simular Sai capabilities](../../capabilities.md)), bounded by this rule in [Simular Sai safety and privacy](../../safety-and-privacy.md): draft-only by default for anything outbound — sending, paying, publishing and deleting stay approval-gated in Sai Needs You, even after a routine is trusted.

NOT VERIFIED: neuro-symbolic replay savings (90% fewer tokens, ~1.5x fewer model calls) are vendor-reported and NOT independently verified here. Confirm the relevant entitlement, limit or behaviour in your own Simular Sai account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure behaviour
If a screen, login or field does not match this Skill, stop that item, screenshot the state in VM View, and queue the exact blocker in Sai Needs You. Never improvise a recipient, amount or destination.
