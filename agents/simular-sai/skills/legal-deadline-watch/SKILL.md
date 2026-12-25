---
name: legal-deadline-watch
description: Track filing/renewal deadlines from a matter list (admin only). Use with Simular Sai when this work recurs across apps or has no API.
---

# Legal deadline watch

[Simular Sai overview](../../README.md) | [skills index](../README.md) | [Repository home](../../../../README.md)

> Unofficial, checked 2026-12-25. A reusable Skill text to adapt and upload under Abilities → Skills; not a Simular-published skill.

## When to use
Track filing/renewal deadlines from a matter list (admin only).

## Machine and trust zone
Run it on your own Windows PC via BYOD when a logged-in desktop app or local network resource is required, with sensitive apps closed first. Keep this Skill's accounts on that machine only.

## Skill instructions (adapt, then upload)
1. Read the matter/deadline list.
2. Compute days remaining per item.
3. Flag anything inside the alert window.
4. Prepare the internal digest.
5. Give no legal advice and file nothing.

## Approval boundary
The first run is watched in VM View end to end; only a correct artifact earns unattended or recurring status.

## Evidence and review
The artifact must carry source links/values beside every derived figure so review is checking, not re-doing. Spot-check the first three runs in Completed Tasks before trusting the cadence.

## Worked example

Illustrative scenario (invented details): tracking grant and filing deadlines that carry real penalties if missed. The job: Track filing/renewal deadlines from a matter list (admin only).

- **Input — Source named in the skill instructions:** "Read the matter/deadline list" — that inbox/folder/system only, nothing adjacent.
- **Input — Machine and trust zone:** the cloud machine named for this job, with only this Skill's accounts signed in.
- **Input — Approval boundary:** record-changing or outbound steps pause in Sai Needs You with exact records shown.

Run: Simular Sai works the method in order — read the matter/deadline list; then compute days remaining per item; then flag anything inside the alert window. The remaining steps (2 more) run only after that checkpoint.

Output (evidence of done): the artifact must carry source links/values beside every derived figure so review is checking, not re-doing. In this scenario that arrives as a register with each date/term quoted from its clause, dated and checkable against the source in under a minute.

Boundary in play: the first run is watched in VM View end to end; only a correct artifact earns unattended or recurring status. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Read the matter/deadline list" goes wrong in that the extraction step silently misses or misreads a field (a date in an attachment, a negated clause, a second page). **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of legal deadline watch.
- **Failure:** A deadline is tracked without its notice period, so the reminder arrives after action is still possible. **Recovery:** record the action-by date (deadline minus notice/preparation time), not only the formal deadline; here that means pausing legal deadline watch and confirming source named in the skill instructions with the owner before continuing.
- **Failure:** An extracted date is the signature date, not the renewal/notice date the register needs. **Recovery:** define each field precisely, quote the clause it came from, and flag ambiguous clauses instead of guessing; here that means pausing legal deadline watch and confirming source named in the skill instructions with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: the artifact must carry source links/values beside every derived figure so review is checking, not re-doing.
- [ ] Inputs actually used were the ones named (source named in the skill instructions; machine and trust zone; approval boundary) — nothing extra was pulled in.
- [ ] Confirm action-by dates include notice and preparation time (for legal deadline watch, against source named in the skill instructions).
- [ ] Verify the register covers every document in the folder, by count (for legal deadline watch, against source named in the skill instructions).
- [ ] Boundary held: the first run is watched in VM View end to end; only a correct artifact earns unattended or recurring status.
- [ ] Uncertain, skipped or guessed items in legal deadline watch are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Deadline systems have a human owner and a backup reminder outside the agent — in legal deadline watch this protects the artifact must carry source links/values beside every derived figure so review is checking, not re-doing.
- This is document handling and tracking, not legal advice; signing, terminating or disputing stays with qualified humans.
- Contracts and regulated documents stay in their restricted home; extracts shared onwards are minimised and redacted.
- Skill-specific boundary for legal deadline watch: the first run is watched in VM View end to end; only a correct artifact earns unattended or recurring status.

## Capability grounding and NOT VERIFIED

Documented basis: whole-desktop GUI work — browsers, desktop apps, file systems and terminals, with software that has no API as the headline case (see [Simular Sai capabilities](../../capabilities.md)), bounded by this rule in [Simular Sai safety and privacy](../../safety-and-privacy.md): regulated data needs Enterprise terms, a DPA and retention answers first — marketing claims are not compliance evidence (NOT VERIFIED for lower plans).

NOT VERIFIED: enterprise SSO/RBAC/SOC 2 claims, retention periods and subprocessors were NOT VERIFIED in this pass. Confirm the relevant entitlement, limit or behaviour in your own Simular Sai account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure behaviour
If a screen, login or field does not match this Skill, stop that item, screenshot the state in VM View, and queue the exact blocker in Sai Needs You. Never improvise a recipient, amount or destination.
