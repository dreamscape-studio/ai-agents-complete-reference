---
name: rabbit-os3-audit-trail-review
description: Audit trail review for rabbit OS3 — use when you review a week of OS3 activity.
---

# rabbit OS3 skill — Audit trail review

[rabbit OS3 reference](../../README.md) | [Category index](../README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../../sources.md).

## When to use

Use this skill when you review a week of OS3 activity.

## Procedure

1. Compare tasks done against tasks wanted
2. Check messages sent in your name
3. Reconcile money and credits
4. Revoke stale access

## Boundary

An unauditable agent does not keep broad access.

## Evidence of done

Weekly review with revocations and rule changes listed.

## Worked example

Illustrative scenario (invented details): connecting a second mailbox and a calendar to an agent that already has one account, without widening access by accident. The job: You review a week of OS3 activity.

- **Input — Connected computer for audit trail review:** the work laptop only; the home desktop and any shared machine stay out of scope.
- **Input — Starting point named in the procedure:** "Compare tasks done against tasks wanted" — read-only inspection first, writes only after approval.
- **Input — Approval gate:** explicit yes per write/delete/install step; a blanket yes at the start does not cover later steps.

Run: rabbit OS3 works the method in order — compare tasks done against tasks wanted; then check messages sent in your name; then reconcile money and credits. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): weekly review with revocations and rule changes listed. In this scenario that arrives as a register entry: what is connected, with what scope, since when, and how to revoke it, dated and checkable against the source in under a minute.

Boundary in play: an unauditable agent does not keep broad access. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Compare tasks done against tasks wanted" goes wrong in that the checking step compares against the agent's own summary instead of the source, so an early error validates itself. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of audit trail review.
- **Failure:** A sign-in prompt or approval request is actually phishing dressed as the service. **Recovery:** reach the service through its known address/app yourself; never approve a sign-in you did not just initiate; in audit trail review specifically, compare the result with the evidence expected (weekly review with revocations and rule changes listed) and treat any mismatch as this failure.
- **Failure:** A dormant connection or old session stays live after the work it was for has ended. **Recovery:** keep a register of connections with dates, and revoke anything unused at each review; here that means pausing audit trail review and confirming connected computer for audit trail review with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: weekly review with revocations and rule changes listed.
- [ ] Inputs actually used were the ones named (connected computer for audit trail review; starting point named in the procedure; approval gate) — nothing extra was pulled in.
- [ ] Confirm a revoked connection actually fails when tested, rather than trusting the settings screen (for audit trail review, against connected computer for audit trail review).
- [ ] Open an exported file and confirm it contains the records you would need if the service vanished (for audit trail review, against connected computer for audit trail review).
- [ ] Boundary held: an unauditable agent does not keep broad access.
- [ ] Uncertain, skipped or guessed items in audit trail review are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Least privilege by default: read-only before write, one account at a time, narrow scopes, revoke what you stop using — in audit trail review this protects weekly review with revocations and rule changes listed.
- Passwords, one-time codes and recovery keys never go into chat, prompts or shared documents.
- Keep your own register of what is connected and your own copies of critical records, so exit is always possible.
- Skill-specific boundary for audit trail review: an unauditable agent does not keep broad access.

## Capability grounding and NOT VERIFIED

Grounding: [rabbit OS3 capabilities](../../capabilities.md) documents work with local files, software and terminal tools through the rabbit agent on Windows, macOS and Linux; [rabbit OS3 safety and privacy](../../safety-and-privacy.md) sets this boundary: approval gates — terminal commands, deletion/overwrite, sending, paying and widening a connected computer's access require your explicit yes. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: the official r1 page warns AI output may be inaccurate; do not rely on it for legal, medical, financial or safety decisions. Confirm the relevant entitlement, limit or behaviour in your own rabbit OS3 account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure mode to watch

If OS3 cannot show the evidence above, treat the task as not done: stop, preserve what exists, and re-brief with the machine, folder, approval gate and evidence named explicitly.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.
