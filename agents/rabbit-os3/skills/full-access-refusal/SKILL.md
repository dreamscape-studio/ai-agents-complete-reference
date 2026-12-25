---
name: rabbit-os3-full-access-refusal
description: Full access refusal for rabbit OS3 — use when you are offered a broad or full-access mode.
---

# rabbit OS3 skill — Full access refusal

[rabbit OS3 reference](../../README.md) | [Category index](../README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../../sources.md).

## When to use

Use this skill when you are offered a broad or full-access mode.

## Procedure

1. Ask what the narrower mode cannot do
2. Test the task in the narrow mode first
3. Record why, if ever, broad access was granted and when it ends

## Boundary

Convenience alone never justifies full access to files, apps and terminal together.

## Evidence of done

A written note of the mode chosen, its expiry and the narrower alternative tried.

## Worked example

Illustrative scenario (invented details): connecting a second mailbox and a calendar to an agent that already has one account, without widening access by accident. The job: You are offered a broad or full-access mode.

- **Input — Connected computer for full access refusal:** the work laptop only; the home desktop and any shared machine stay out of scope.
- **Input — Starting point named in the procedure:** "Ask what the narrower mode cannot do" — read-only inspection first, writes only after approval.
- **Input — Approval gate:** explicit yes per write/delete/install step; a blanket yes at the start does not cover later steps.

Run: rabbit OS3 works the method in order — ask what the narrower mode cannot do; then test the task in the narrow mode first; then record why, if ever, broad access was granted and when it ends.

Output (evidence of done): a written note of the mode chosen, its expiry and the narrower alternative tried. In this scenario that arrives as a register entry: what is connected, with what scope, since when, and how to revoke it, dated and checkable against the source in under a minute.

Boundary in play: convenience alone never justifies full access to files, apps and terminal together. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Record why, if ever, broad access was granted and when it ends" goes wrong in that the access step grants or copies more than the task needs, and the excess is invisible until reviewed. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of full access refusal.
- **Failure:** Export or exit is assumed possible but the data comes out incomplete or in an unusable form. **Recovery:** run the export before you depend on it and open the result to confirm it is complete and readable; for full access refusal, re-check connected computer for full access refusal against the source before re-running.
- **Failure:** A connection is granted broader scope than the task needs (full mailbox instead of one folder, write instead of read). **Recovery:** grant the narrowest scope first, test, and widen only against a named need; record what was granted and why; for full access refusal, re-check connected computer for full access refusal against the source before re-running.

## Verification checklist

- [ ] Evidence exists and matches the brief: a written note of the mode chosen, its expiry and the narrower alternative tried.
- [ ] Inputs actually used were the ones named (connected computer for full access refusal; starting point named in the procedure; approval gate) — nothing extra was pulled in.
- [ ] List active connections/sessions in the service itself and match them against your register (for full access refusal, against connected computer for full access refusal).
- [ ] Confirm a revoked connection actually fails when tested, rather than trusting the settings screen (for full access refusal, against connected computer for full access refusal).
- [ ] Boundary held: convenience alone never justifies full access to files, apps and terminal together.
- [ ] Uncertain, skipped or guessed items in full access refusal are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Passwords, one-time codes and recovery keys never go into chat, prompts or shared documents — in full access refusal this protects a written note of the mode chosen, its expiry and the narrower alternative tried.
- Least privilege by default: read-only before write, one account at a time, narrow scopes, revoke what you stop using.
- Keep your own register of what is connected and your own copies of critical records, so exit is always possible.
- Skill-specific boundary for full access refusal: convenience alone never justifies full access to files, apps and terminal together.

## Capability grounding and NOT VERIFIED

Grounding: [rabbit OS3 capabilities](../../capabilities.md) documents work with local files, software and terminal tools through the rabbit agent on Windows, macOS and Linux; [rabbit OS3 safety and privacy](../../safety-and-privacy.md) sets this boundary: least privilege — read-only before write, one machine/folder scope at a time, revoke what you stop using. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: the official r1 page warns AI output may be inaccurate; do not rely on it for legal, medical, financial or safety decisions. Confirm the relevant entitlement, limit or behaviour in your own rabbit OS3 account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure mode to watch

If OS3 cannot show the evidence above, treat the task as not done: stop, preserve what exists, and re-brief with the machine, folder, approval gate and evidence named explicitly.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.
