---
name: rabbit-os3-exit-and-export-drill
description: Exit and export drill for rabbit OS3 — use when you test leaving OS3 before you need to.
---

# rabbit OS3 skill — Exit and export drill

[rabbit OS3 reference](../../README.md) | [Category index](../README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../../sources.md).

## When to use

Use this skill when you test leaving OS3 before you need to.

## Procedure

1. Export open tasks, routines, memory notes and confirmations
2. List every connection and its revocation path
3. Confirm you can work a day without it

## Boundary

Exit readiness is tested, not assumed.

## Evidence of done

Export bundle plus revocation list, dated.

## Worked example

Illustrative scenario (invented details): reviewing who and what can reach a shared workspace before a new collaborator joins. The job: You test leaving OS3 before you need to.

- **Input — Connected computer for exit and export drill:** the work laptop only; the home desktop and any shared machine stay out of scope.
- **Input — Starting point named in the procedure:** "Export open tasks, routines, memory notes and confirmations" — read-only inspection first, writes only after approval.
- **Input — Approval gate:** explicit yes per write/delete/install step; a blanket yes at the start does not cover later steps.

Run: rabbit OS3 works the method in order — export open tasks, routines, memory notes and confirmations; then list every connection and its revocation path; then confirm you can work a day without it.

Output (evidence of done): export bundle plus revocation list, dated. In this scenario that arrives as a register entry: what is connected, with what scope, since when, and how to revoke it, dated and checkable against the source in under a minute.

Boundary in play: exit readiness is tested, not assumed. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Export open tasks, routines, memory notes and confirmations" goes wrong in that the access step grants or copies more than the task needs, and the excess is invisible until reviewed. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of exit and export drill.
- **Failure:** A sign-in prompt or approval request is actually phishing dressed as the service. **Recovery:** reach the service through its known address/app yourself; never approve a sign-in you did not just initiate; for exit and export drill, re-check connected computer for exit and export drill against the source before re-running.
- **Failure:** Export or exit is assumed possible but the data comes out incomplete or in an unusable form. **Recovery:** run the export before you depend on it and open the result to confirm it is complete and readable; in exit and export drill specifically, compare the result with the evidence expected (export bundle plus revocation list, dated) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: export bundle plus revocation list, dated.
- [ ] Inputs actually used were the ones named (connected computer for exit and export drill; starting point named in the procedure; approval gate) — nothing extra was pulled in.
- [ ] Open an exported file and confirm it contains the records you would need if the service vanished (for exit and export drill, against connected computer for exit and export drill).
- [ ] List active connections/sessions in the service itself and match them against your register (for exit and export drill, against connected computer for exit and export drill).
- [ ] Boundary held: exit readiness is tested, not assumed.
- [ ] Uncertain, skipped or guessed items in exit and export drill are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Keep your own register of what is connected and your own copies of critical records, so exit is always possible — in exit and export drill this protects export bundle plus revocation list, dated.
- Least privilege by default: read-only before write, one account at a time, narrow scopes, revoke what you stop using.
- Passwords, one-time codes and recovery keys never go into chat, prompts or shared documents.
- Skill-specific boundary for exit and export drill: exit readiness is tested, not assumed.

## Capability grounding and NOT VERIFIED

Grounding: [rabbit OS3 capabilities](../../capabilities.md) documents work with local files, software and terminal tools through the rabbit agent on Windows, macOS and Linux; [rabbit OS3 safety and privacy](../../safety-and-privacy.md) sets this boundary: approval gates — terminal commands, deletion/overwrite, sending, paying and widening a connected computer's access require your explicit yes. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: the official r1 page warns AI output may be inaccurate; do not rely on it for legal, medical, financial or safety decisions. Confirm the relevant entitlement, limit or behaviour in your own rabbit OS3 account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure mode to watch

If OS3 cannot show the evidence above, treat the task as not done: stop, preserve what exists, and re-brief with the machine, folder, approval gate and evidence named explicitly.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.
