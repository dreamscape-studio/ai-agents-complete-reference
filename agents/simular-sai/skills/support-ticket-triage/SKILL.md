---
name: support-ticket-triage
description: Triage a support queue into urgency, duplicates and draft replies. Use with Simular Sai when this work recurs across apps or has no API.
---

# Support ticket triage digest

[Simular Sai overview](../../README.md) | [skills index](../README.md) | [Repository home](../../../../README.md)

> Unofficial, checked 2026-12-25. A reusable Skill text to adapt and upload under Abilities → Skills; not a Simular-published skill.

## When to use
Triage a support queue into urgency, duplicates and draft replies.

## Machine and trust zone
Run it on a dedicated cloud Windows computer, so the run continues with your laptop closed and its sessions stay isolated from your personal desktop. Keep this Skill's accounts on that machine only.

## Skill instructions (adapt, then upload)
1. Group tickets by issue and account.
2. Flag duplicates and SLA risks.
3. Draft replies from the approved help content.
4. Escalate anything mentioning refunds, security or legal.
5. Send nothing.

## Approval boundary
Record-changing steps pause for approval with the exact records and amounts shown; read-only steps proceed.

## Evidence and review
Unverified items are marked as such in the output; Sai queues blockers instead of guessing owners, amounts or dates. Spot-check the first three runs in Completed Tasks before trusting the cadence.

## Worked example

Illustrative scenario (invented details): a Monday-morning queue of sixty tickets, a third of them the same known issue. The job: Triage a support queue into urgency, duplicates and draft replies.

- **Input — Source named in the skill instructions:** "Group tickets by issue and account" — that inbox/folder/system only, nothing adjacent.
- **Input — Machine and trust zone:** the cloud machine named for this job, with only this Skill's accounts signed in.
- **Input — Approval boundary:** record-changing or outbound steps pause in Sai Needs You with exact records shown.

Run: Simular Sai works the method in order — group tickets by issue and account; then flag duplicates and SLA risks; then draft replies from the approved help content. The remaining steps (2 more) run only after that checkpoint.

Output (evidence of done): unverified items are marked as such in the output; Sai queues blockers instead of guessing owners, amounts or dates. In this scenario that arrives as handled tickets sampled end to end, closures backed by resolution evidence, dated and checkable against the source in under a minute.

Boundary in play: record-changing steps pause for approval with the exact records and amounts shown; read-only steps proceed. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Draft replies from the approved help content" goes wrong in that the drafting step produces fluent text with one wrong fact (name, date, amount) that reads as authoritative. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of support ticket triage digest.
- **Failure:** A macro/template reply answers a question the customer did not ask. **Recovery:** match templates to the actual issue, personalise the decisive sentence, and sample-check before bulk use; in support ticket triage digest specifically, compare the result with the evidence expected (unverified items are marked as such in the output; Sai queues blockers instead of guessing owners, amounts or dates) and treat any mismatch as this failure.
- **Failure:** A ticket is closed as resolved because a reply was sent, not because the problem is fixed. **Recovery:** closure requires evidence the issue is resolved or the customer confirms; sent is not solved; for support ticket triage digest, re-check source named in the skill instructions against the source before re-running.

## Verification checklist

- [ ] Evidence exists and matches the brief: unverified items are marked as such in the output; Sai queues blockers instead of guessing owners, amounts or dates.
- [ ] Inputs actually used were the ones named (source named in the skill instructions; machine and trust zone; approval boundary) — nothing extra was pulled in.
- [ ] Confirm closures have resolution evidence, not just sent replies (for support ticket triage digest, against source named in the skill instructions).
- [ ] Check queue counts by category match the support system itself (for support ticket triage digest, against source named in the skill instructions).
- [ ] Boundary held: record-changing steps pause for approval with the exact records and amounts shown; read-only steps proceed.
- [ ] Uncertain, skipped or guessed items in support ticket triage digest are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Customer personal and account data stays inside the support system; summaries shared onwards are minimised — in support ticket triage digest this protects unverified items are marked as such in the output; Sai queues blockers instead of guessing owners, amounts or dates.
- Replies are drafts for approval until a long clean track record earns narrow auto-send for named categories.
- Refunds, credits and account changes are approval-gated with amounts shown.
- Skill-specific boundary for support ticket triage digest: record-changing steps pause for approval with the exact records and amounts shown; read-only steps proceed.

## Capability grounding and NOT VERIFIED

Grounding: [Simular Sai capabilities](../../capabilities.md) documents whole-desktop GUI work — browsers, desktop apps, file systems and terminals, with software that has no API as the headline case; [Simular Sai safety and privacy](../../safety-and-privacy.md) sets this boundary: draft-only by default for anything outbound — sending, paying, publishing and deleting stay approval-gated in Sai Needs You, even after a routine is trusted. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: the full one-click Tools catalogue was NOT VERIFIED from the pages checked. Confirm the relevant entitlement, limit or behaviour in your own Simular Sai account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure behaviour
If a screen, login or field does not match this Skill, stop that item, screenshot the state in VM View, and queue the exact blocker in Sai Needs You. Never improvise a recipient, amount or destination.
