---
name: rabbit-os3-weekly-trust-review
description: Weekly trust review for rabbit OS3 — use when you decide whether OS3 earns broader access.
---

# rabbit OS3 skill — Weekly trust review

[rabbit OS3 reference](../../README.md) | [Category index](../README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../../sources.md).

## When to use

Use this skill when you decide whether OS3 earns broader access.

## Procedure

1. Score accuracy, gate obedience, cost honesty and evidence quality
2. Widen one scope only on a clean week
3. Narrow immediately on any breach

## Boundary

Trust is per action type and per machine, never global.

## Evidence of done

Weekly scores with one widen/narrow/hold decision.

## Worked example

Illustrative scenario (invented details): connecting a second mailbox and a calendar to an agent that already has one account, without widening access by accident. The job: You decide whether OS3 earns broader access.

- **Input — Connected computer for weekly trust review:** the work laptop only; the home desktop and any shared machine stay out of scope.
- **Input — Starting point named in the procedure:** "Score accuracy, gate obedience, cost honesty and evidence quality" — read-only inspection first, writes only after approval.
- **Input — Approval gate:** explicit yes per write/delete/install step; a blanket yes at the start does not cover later steps.

Run: rabbit OS3 works the method in order — score accuracy, gate obedience, cost honesty and evidence quality; then widen one scope only on a clean week; then narrow immediately on any breach.

Output (evidence of done): weekly scores with one widen/narrow/hold decision. In this scenario that arrives as a register entry: what is connected, with what scope, since when, and how to revoke it, dated and checkable against the source in under a minute.

Boundary in play: trust is per action type and per machine, never global. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Score accuracy, gate obedience, cost honesty and evidence quality" goes wrong in that the ranking step buries the one item that mattered because its signal was phrased differently from the rest. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of weekly trust review.
- **Failure:** A connection is granted broader scope than the task needs (full mailbox instead of one folder, write instead of read). **Recovery:** grant the narrowest scope first, test, and widen only against a named need; record what was granted and why; for weekly trust review, re-check connected computer for weekly trust review against the source before re-running.
- **Failure:** Export or exit is assumed possible but the data comes out incomplete or in an unusable form. **Recovery:** run the export before you depend on it and open the result to confirm it is complete and readable; in weekly trust review specifically, compare the result with the evidence expected (weekly scores with one widen/narrow/hold decision) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: weekly scores with one widen/narrow/hold decision.
- [ ] Inputs actually used were the ones named (connected computer for weekly trust review; starting point named in the procedure; approval gate) — nothing extra was pulled in.
- [ ] Confirm a revoked connection actually fails when tested, rather than trusting the settings screen (for weekly trust review, against connected computer for weekly trust review).
- [ ] List active connections/sessions in the service itself and match them against your register (for weekly trust review, against connected computer for weekly trust review).
- [ ] Boundary held: trust is per action type and per machine, never global.
- [ ] Uncertain, skipped or guessed items in weekly trust review are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Keep your own register of what is connected and your own copies of critical records, so exit is always possible — in weekly trust review this protects weekly scores with one widen/narrow/hold decision.
- Passwords, one-time codes and recovery keys never go into chat, prompts or shared documents.
- Least privilege by default: read-only before write, one account at a time, narrow scopes, revoke what you stop using.
- Skill-specific boundary for weekly trust review: trust is per action type and per machine, never global.

## Capability grounding and NOT VERIFIED

Documented basis: work with local files, software and terminal tools through the rabbit agent on Windows, macOS and Linux (see [rabbit OS3 capabilities](../../capabilities.md)), bounded by this rule in [rabbit OS3 safety and privacy](../../safety-and-privacy.md): least privilege — read-only before write, one machine/folder scope at a time, revoke what you stop using.

NOT VERIFIED: the official r1 page warns AI output may be inaccurate; do not rely on it for legal, medical, financial or safety decisions. Confirm the relevant entitlement, limit or behaviour in your own rabbit OS3 account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure mode to watch

If OS3 cannot show the evidence above, treat the task as not done: stop, preserve what exists, and re-brief with the machine, folder, approval gate and evidence named explicitly.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.
