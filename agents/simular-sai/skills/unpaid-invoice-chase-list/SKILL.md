---
name: unpaid-invoice-chase-list
description: Build a weekly unpaid/overdue list with draft reminders, sending nothing. Use with Simular Sai when this work recurs across apps or has no API.
---

# Unpaid invoice chase list

[Simular Sai overview](../../README.md) | [skills index](../README.md) | [Repository home](../../../../README.md)

> Unofficial, checked 2026-12-25. A reusable Skill text to adapt and upload under Abilities → Skills; not a Simular-published skill.

## When to use
Build a weekly unpaid/overdue list with draft reminders, sending nothing.

## Machine and trust zone
Run it on your own Mac via BYOD when local files or Mac-only software are involved, accepting the machine must stay awake with the Sai Agent running. Keep this Skill's accounts on that machine only.

## Skill instructions (adapt, then upload)
1. Read the accounting app's unpaid view.
2. Bucket by days overdue.
3. Attach invoice number, amount and last contact date.
4. Draft a polite reminder per account in a separate column.
5. Flag disputed or part-paid items for a human.
6. Stop before any send.

## Approval boundary
The first run is watched in VM View end to end; only a correct artifact earns unattended or recurring status.

## Evidence and review
The artifact must carry source links/values beside every derived figure so review is checking, not re-doing. Spot-check the first three runs in Completed Tasks before trusting the cadence.

## Worked example

Illustrative scenario (invented details): a group chat that needs one clear decision from five busy people before Friday. The job: Build a weekly unpaid/overdue list with draft reminders, sending nothing.

- **Input — Source named in the skill instructions:** "Read the accounting app's unpaid view" — that inbox/folder/system only, nothing adjacent.
- **Input — Machine and trust zone:** the cloud machine named for this job, with only this Skill's accounts signed in.
- **Input — Approval boundary:** record-changing or outbound steps pause in Sai Needs You with exact records shown.

Run: Simular Sai works the method in order — read the accounting app's unpaid view; then bucket by days overdue; then attach invoice number, amount and last contact date. The remaining steps (3 more) run only after that checkpoint.

Output (evidence of done): the artifact must carry source links/values beside every derived figure so review is checking, not re-doing. In this scenario that arrives as a numbered set of drafts, each labelled with recipient and intended send time, dated and checkable against the source in under a minute.

Boundary in play: the first run is watched in VM View end to end; only a correct artifact earns unattended or recurring status. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Read the accounting app's unpaid view" goes wrong in that the extraction step silently misses or misreads a field (a date in an attachment, a negated clause, a second page). **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of unpaid invoice chase list.
- **Failure:** A draft is sent in your name with a commitment, date or tone you never approved. **Recovery:** keep drafts unsent by default; approval must cover the exact final wording, not an earlier version of it; for unpaid invoice chase list, re-check source named in the skill instructions against the source before re-running.
- **Failure:** A sensitive topic is raised in a channel where the wrong audience can see it. **Recovery:** check the audience of the channel before drafting, and move the topic to a private channel if anyone unintended is present; here that means pausing unpaid invoice chase list and confirming source named in the skill instructions with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: the artifact must carry source links/values beside every derived figure so review is checking, not re-doing.
- [ ] Inputs actually used were the ones named (source named in the skill instructions; machine and trust zone; approval boundary) — nothing extra was pulled in.
- [ ] Read the exact final draft once as the recipient: recipient, commitment, date and tone all as intended (for unpaid invoice chase list, against source named in the skill instructions).
- [ ] Check that no other thread received a copy, forward or summary of this exchange (for unpaid invoice chase list, against source named in the skill instructions).
- [ ] Boundary held: the first run is watched in VM View end to end; only a correct artifact earns unattended or recurring status.
- [ ] Uncertain, skipped or guessed items in unpaid invoice chase list are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Chasing stops at the ceiling you set — frequency, tone and final step are decided before the first message, not improvised — in unpaid invoice chase list this protects the artifact must carry source links/values beside every derived figure so review is checking, not re-doing.
- Private details from other threads, health or money context, and third-party personal data stay out of drafts unless you put them there.
- Nothing is sent in your name without your explicit yes on the exact text; silence or an emoji is not approval.
- Skill-specific boundary for unpaid invoice chase list: the first run is watched in VM View end to end; only a correct artifact earns unattended or recurring status.

## Capability grounding and NOT VERIFIED

This skill relies on Routines — a sentence plus a cadence, with proven one-off tasks set recurring in one click, as documented in [Simular Sai capabilities](../../capabilities.md). The governing rule from [Simular Sai safety and privacy](../../safety-and-privacy.md) is: draft-only by default for anything outbound — sending, paying, publishing and deleting stay approval-gated in Sai Needs You, even after a routine is trusted.

NOT VERIFIED: enterprise SSO/RBAC/SOC 2 claims, retention periods and subprocessors were NOT VERIFIED in this pass. Confirm the relevant entitlement, limit or behaviour in your own Simular Sai account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure behaviour
If a screen, login or field does not match this Skill, stop that item, screenshot the state in VM View, and queue the exact blocker in Sai Needs You. Never improvise a recipient, amount or destination.
