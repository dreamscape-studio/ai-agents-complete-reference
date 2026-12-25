---
name: rabbit-os3-privacy-data-map
description: Privacy data map for rabbit OS3 — use when you connect accounts, computers and channels.
---

# rabbit OS3 skill — Privacy data map

[rabbit OS3 reference](../../README.md) | [Category index](../README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../../sources.md).

## When to use

Use this skill when you connect accounts, computers and channels.

## Procedure

1. Map what data flows to rabbit, model providers and each connected machine
2. Note retention unknowns
3. Reduce flows you cannot justify

## Boundary

Unknown retention is marked not verified, not assumed safe.

## Evidence of done

Data-flow map with unknowns labelled not verified.

## Worked example

Illustrative scenario (invented details): reviewing who and what can reach a shared workspace before a new collaborator joins. The job: You connect accounts, computers and channels.

- **Input — Connected computer for privacy data map:** the work laptop only; the home desktop and any shared machine stay out of scope.
- **Input — Starting point named in the procedure:** "Map what data flows to rabbit, model providers and each connected machine" — read-only inspection first, writes only after approval.
- **Input — Approval gate:** explicit yes per write/delete/install step; a blanket yes at the start does not cover later steps.

Run: rabbit OS3 works the method in order — map what data flows to rabbit, model providers and each connected machine; then note retention unknowns; then reduce flows you cannot justify.

Output (evidence of done): data-flow map with unknowns labelled not verified. In this scenario that arrives as a register entry: what is connected, with what scope, since when, and how to revoke it, dated and checkable against the source in under a minute.

Boundary in play: unknown retention is marked not verified, not assumed safe. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Map what data flows to rabbit, model providers and each connected machine" goes wrong in that the access step grants or copies more than the task needs, and the excess is invisible until reviewed. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of privacy data map.
- **Failure:** A sign-in prompt or approval request is actually phishing dressed as the service. **Recovery:** reach the service through its known address/app yourself; never approve a sign-in you did not just initiate; here that means pausing privacy data map and confirming connected computer for privacy data map with the owner before continuing.
- **Failure:** A connection is granted broader scope than the task needs (full mailbox instead of one folder, write instead of read). **Recovery:** grant the narrowest scope first, test, and widen only against a named need; record what was granted and why; here that means pausing privacy data map and confirming connected computer for privacy data map with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: data-flow map with unknowns labelled not verified.
- [ ] Inputs actually used were the ones named (connected computer for privacy data map; starting point named in the procedure; approval gate) — nothing extra was pulled in.
- [ ] List active connections/sessions in the service itself and match them against your register (for privacy data map, against connected computer for privacy data map).
- [ ] Confirm a revoked connection actually fails when tested, rather than trusting the settings screen (for privacy data map, against connected computer for privacy data map).
- [ ] Boundary held: unknown retention is marked not verified, not assumed safe.
- [ ] Uncertain, skipped or guessed items in privacy data map are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Least privilege by default: read-only before write, one account at a time, narrow scopes, revoke what you stop using — in privacy data map this protects data-flow map with unknowns labelled not verified.
- Keep your own register of what is connected and your own copies of critical records, so exit is always possible.
- Passwords, one-time codes and recovery keys never go into chat, prompts or shared documents.
- Skill-specific boundary for privacy data map: unknown retention is marked not verified, not assumed safe.

## Capability grounding and NOT VERIFIED

Grounding: [rabbit OS3 capabilities](../../capabilities.md) documents work with local files, software and terminal tools through the rabbit agent on Windows, macOS and Linux; [rabbit OS3 safety and privacy](../../safety-and-privacy.md) sets this boundary: approval gates — terminal commands, deletion/overwrite, sending, paying and widening a connected computer's access require your explicit yes. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: the official r1 page warns AI output may be inaccurate; do not rely on it for legal, medical, financial or safety decisions. Confirm the relevant entitlement, limit or behaviour in your own rabbit OS3 account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure mode to watch

If OS3 cannot show the evidence above, treat the task as not done: stop, preserve what exists, and re-brief with the machine, folder, approval gate and evidence named explicitly.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.
