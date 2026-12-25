---
name: webinar-followup-pack
description: Build post-webinar follow-up drafts from attendance data. Use with Simular Sai when this work recurs across apps or has no API.
---

# Webinar follow-up pack

[Simular Sai overview](../../README.md) | [skills index](../README.md) | [Repository home](../../../../README.md)

> Unofficial, checked 2026-12-25. A reusable Skill text to adapt and upload under Abilities → Skills; not a Simular-published skill.

## When to use
Build post-webinar follow-up drafts from attendance data.

## Machine and trust zone
Run it on a dedicated cloud Windows computer, so the run continues with your laptop closed and its sessions stay isolated from your personal desktop. Keep this Skill's accounts on that machine only.

## Skill instructions (adapt, then upload)
1. Pull attendance and questions from the named platform.
2. Segment attended vs registered-only.
3. Draft follow-up emails per segment.
4. Log questions needing answers.
5. Send nothing.

## Approval boundary
Record-changing steps pause for approval with the exact records and amounts shown; read-only steps proceed.

## Evidence and review
Unverified items are marked as such in the output; Sai queues blockers instead of guessing owners, amounts or dates. Spot-check the first three runs in Completed Tasks before trusting the cadence.

## Worked example

Illustrative scenario (invented details): following up eighty webinar registrants without spamming the ones who already bought. The job: Build post-webinar follow-up drafts from attendance data.

- **Input — Source named in the skill instructions:** "Pull attendance and questions from the named platform" — that inbox/folder/system only, nothing adjacent.
- **Input — Machine and trust zone:** the cloud machine named for this job, with only this Skill's accounts signed in.
- **Input — Approval boundary:** record-changing or outbound steps pause in Sai Needs You with exact records shown.

Run: Simular Sai works the method in order — pull attendance and questions from the named platform; then segment attended vs registered-only; then draft follow-up emails per segment. The remaining steps (2 more) run only after that checkpoint.

Output (evidence of done): unverified items are marked as such in the output; Sai queues blockers instead of guessing owners, amounts or dates. In this scenario that arrives as queued items previewed as the audience will see them, suppression counts included, dated and checkable against the source in under a minute.

Boundary in play: record-changing steps pause for approval with the exact records and amounts shown; read-only steps proceed. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Pull attendance and questions from the named platform" goes wrong in that the extraction step silently misses or misreads a field (a date in an attachment, a negated clause, a second page). **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of webinar follow-up pack.
- **Failure:** Engagement or spend figures are reported from the wrong period or account. **Recovery:** state period, account and source beside every figure and reconcile one number by hand; here that means pausing webinar follow-up pack and confirming source named in the skill instructions with the owner before continuing.
- **Failure:** Follow-up messages reach people who already converted, unsubscribed or asked to stop. **Recovery:** suppress against current customer/unsubscribe lists immediately before sending, not when the list was built; for webinar follow-up pack, re-check source named in the skill instructions against the source before re-running.

## Verification checklist

- [ ] Evidence exists and matches the brief: unverified items are marked as such in the output; Sai queues blockers instead of guessing owners, amounts or dates.
- [ ] Inputs actually used were the ones named (source named in the skill instructions; machine and trust zone; approval boundary) — nothing extra was pulled in.
- [ ] Reconcile one reported figure against the source platform (for webinar follow-up pack, against source named in the skill instructions).
- [ ] Confirm suppression was applied against today's lists, with counts (for webinar follow-up pack, against source named in the skill instructions).
- [ ] Boundary held: record-changing steps pause for approval with the exact records and amounts shown; read-only steps proceed.
- [ ] Uncertain, skipped or guessed items in webinar follow-up pack are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Audience lists are used within consent and platform rules; suppression lists are honoured every send — in webinar follow-up pack this protects unverified items are marked as such in the output; Sai queues blockers instead of guessing owners, amounts or dates.
- Claims in content must be substantiated and current; the agent does not invent testimonials or figures.
- Publishing and sending are approval-gated; scheduling is not approval to publish whatever is in the queue.
- Skill-specific boundary for webinar follow-up pack: record-changing steps pause for approval with the exact records and amounts shown; read-only steps proceed.

## Capability grounding and NOT VERIFIED

Documented basis: the example workloads Simular itself names (invoices into accounting with unpaid tracking, prospect lists into a CRM, dashboard reports, status chasing, spreadsheet and document work) (see [Simular Sai capabilities](../../capabilities.md)), bounded by this rule in [Simular Sai safety and privacy](../../safety-and-privacy.md): draft-only by default for anything outbound — sending, paying, publishing and deleting stay approval-gated in Sai Needs You, even after a routine is trusted.

NOT VERIFIED: the full one-click Tools catalogue was NOT VERIFIED from the pages checked. Confirm the relevant entitlement, limit or behaviour in your own Simular Sai account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure behaviour
If a screen, login or field does not match this Skill, stop that item, screenshot the state in VM View, and queue the exact blocker in Sai Needs You. Never improvise a recipient, amount or destination.
