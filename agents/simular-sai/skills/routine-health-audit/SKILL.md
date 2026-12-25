---
name: routine-health-audit
description: Audit scheduled routines for failures, drift and cost. Use with Simular Sai when this work recurs across apps or has no API.
---

# Routine health audit

[Simular Sai overview](../../README.md) | [skills index](../README.md) | [Repository home](../../../../README.md)

> Unofficial, checked 2026-12-25. A reusable Skill text to adapt and upload under Abilities → Skills; not a Simular-published skill.

## When to use
Audit scheduled routines for failures, drift and cost.

## Machine and trust zone
Run it on a dedicated cloud Windows computer, so the run continues with your laptop closed and its sessions stay isolated from your personal desktop. Keep this Skill's accounts on that machine only.

## Skill instructions (adapt, then upload)
1. List routines with last run, status and credits.
2. Flag failures, approval waits and cost creep.
3. Compare artifacts against the charter.
4. Recommend pause/re-brief/promote per routine.
5. Change nothing unapproved.

## Approval boundary
Reading and drafting may run unattended; sending, paying, deleting, publishing and sign-ins stop in Sai Needs You for a human decision.

## Evidence and review
Completed Tasks Summary must reconcile with Artifacts and History; any silent retry or skipped item is reported, not buried. Spot-check the first three runs in Completed Tasks before trusting the cadence.

## Worked example

Illustrative scenario (invented details): a standing watch on an inbox for anything from one sender, running quietly for a month. The job: Audit scheduled routines for failures, drift and cost.

- **Input — Source named in the skill instructions:** "List routines with last run, status and credits" — that inbox/folder/system only, nothing adjacent.
- **Input — Machine and trust zone:** the cloud machine named for this job, with only this Skill's accounts signed in.
- **Input — Approval boundary:** record-changing or outbound steps pause in Sai Needs You with exact records shown.

Run: Simular Sai works the method in order — list routines with last run, status and credits; then flag failures, approval waits and cost creep; then compare artifacts against the charter. The remaining steps (2 more) run only after that checkpoint.

Output (evidence of done): completed Tasks Summary must reconcile with Artifacts and History; any silent retry or skipped item is reported, not buried. In this scenario that arrives as a firing log for the first week: trigger, item, action taken, true or false positive, dated and checkable against the source in under a minute.

Boundary in play: reading and drafting may run unattended; sending, paying, deleting, publishing and sign-ins stop in Sai Needs You for a human decision. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Compare artifacts against the charter" goes wrong in that the checking step compares against the agent's own summary instead of the source, so an early error validates itself. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of routine health audit.
- **Failure:** A trigger fires on look-alike events and produces noise until the user stops reading the alerts. **Recovery:** tighten the trigger wording with a negative example, and audit the first week of firings before trusting it; in routine health audit specifically, compare the result with the evidence expected (completed Tasks Summary must reconcile with Artifacts and History; any silent retry or skipped item is reported, not buried) and treat any mismatch as this failure.
- **Failure:** Two automations act on the same item and duplicate messages, entries or chases. **Recovery:** give each automation one canonical job and a suppression rule for items already handled; here that means pausing routine health audit and confirming source named in the skill instructions with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: completed Tasks Summary must reconcile with Artifacts and History; any silent retry or skipped item is reported, not buried.
- [ ] Inputs actually used were the ones named (source named in the skill instructions; machine and trust zone; approval boundary) — nothing extra was pulled in.
- [ ] Review the last several firings and confirm each was a true positive worth acting on (for routine health audit, against source named in the skill instructions).
- [ ] Check consumption (credits, allowance, messages sent) against the budget you set (for routine health audit, against source named in the skill instructions).
- [ ] Boundary held: reading and drafting may run unattended; sending, paying, deleting, publishing and sign-ins stop in Sai Needs You for a human decision.
- [ ] Uncertain, skipped or guessed items in routine health audit are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Automations that send, spend or book carry the same approval gates as interactive work — background does not mean unsupervised — in routine health audit this protects completed Tasks Summary must reconcile with Artifacts and History; any silent retry or skipped item is reported, not buried.
- Trigger scope is the narrowest that catches the real event; broad watches over private accounts need explicit justification.
- Every automation has a named owner, a pause method and a review date; orphaned automations get switched off.
- Skill-specific boundary for routine health audit: reading and drafting may run unattended; sending, paying, deleting, publishing and sign-ins stop in Sai Needs You for a human decision.

## Capability grounding and NOT VERIFIED

Grounding: [Simular Sai capabilities](../../capabilities.md) documents Routines — a sentence plus a cadence, with proven one-off tasks set recurring in one click; [Simular Sai safety and privacy](../../safety-and-privacy.md) sets this boundary: regulated data needs Enterprise terms, a DPA and retention answers first — marketing claims are not compliance evidence (NOT VERIFIED for lower plans). Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: the full one-click Tools catalogue was NOT VERIFIED from the pages checked. Confirm the relevant entitlement, limit or behaviour in your own Simular Sai account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure behaviour
If a screen, login or field does not match this Skill, stop that item, screenshot the state in VM View, and queue the exact blocker in Sai Needs You. Never improvise a recipient, amount or destination.
