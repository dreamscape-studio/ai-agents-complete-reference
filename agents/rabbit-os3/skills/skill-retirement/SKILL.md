---
name: rabbit-os3-skill-retirement
description: Skill retirement for rabbit OS3 — use when a taught task is obsolete or risky.
---

# rabbit OS3 skill — Skill retirement

[rabbit OS3 reference](../../README.md) | [Category index](../README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../../sources.md).

## When to use

Use this skill when a taught task is obsolete or risky.

## Procedure

1. Disable it rather than editing it into something else
2. Note what replaces it
3. Check no routine still calls it

## Boundary

Retired skills that touched money, messages or files get a final audit.

## Evidence of done

Retirement note with replacement and last-run date.

## Worked example

Illustrative scenario (invented details): a standing watch on an inbox for anything from one sender, running quietly for a month. The job: A taught task is obsolete or risky.

- **Input — Connected computer for skill retirement:** the work laptop only; the home desktop and any shared machine stay out of scope.
- **Input — Starting point named in the procedure:** "Disable it rather than editing it into something else" — read-only inspection first, writes only after approval.
- **Input — Approval gate:** explicit yes per write/delete/install step; a blanket yes at the start does not cover later steps.

Run: rabbit OS3 works the method in order — disable it rather than editing it into something else; then note what replaces it; then check no routine still calls it.

Output (evidence of done): retirement note with replacement and last-run date. In this scenario that arrives as a firing log for the first week: trigger, item, action taken, true or false positive, dated and checkable against the source in under a minute.

Boundary in play: retired skills that touched money, messages or files get a final audit. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Allowance or credits are consumed by background work, leaving nothing for interactive tasks. **Recovery:** budget background work separately and review consumption weekly against the cap; in skill retirement specifically, compare the result with the evidence expected (retirement note with replacement and last-run date) and treat any mismatch as this failure.
- **Failure:** Two automations act on the same item and duplicate messages, entries or chases. **Recovery:** give each automation one canonical job and a suppression rule for items already handled; in skill retirement specifically, compare the result with the evidence expected (retirement note with replacement and last-run date) and treat any mismatch as this failure.
- **Failure:** A trigger fires on look-alike events and produces noise until the user stops reading the alerts. **Recovery:** tighten the trigger wording with a negative example, and audit the first week of firings before trusting it; here that means pausing skill retirement and confirming connected computer for skill retirement with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: retirement note with replacement and last-run date.
- [ ] Inputs actually used were the ones named (connected computer for skill retirement; starting point named in the procedure; approval gate) — nothing extra was pulled in.
- [ ] Review the last several firings and confirm each was a true positive worth acting on (for skill retirement, against connected computer for skill retirement).
- [ ] Check consumption (credits, allowance, messages sent) against the budget you set (for skill retirement, against connected computer for skill retirement).
- [ ] Boundary held: retired skills that touched money, messages or files get a final audit.
- [ ] Uncertain, skipped or guessed items in skill retirement are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Trigger scope is the narrowest that catches the real event; broad watches over private accounts need explicit justification — in skill retirement this protects retirement note with replacement and last-run date.
- Automations that send, spend or book carry the same approval gates as interactive work — background does not mean unsupervised.
- Every automation has a named owner, a pause method and a review date; orphaned automations get switched off.
- Skill-specific boundary for skill retirement: retired skills that touched money, messages or files get a final audit.

## Capability grounding and NOT VERIFIED

Documented basis: persistent memory/context and skills, with longer tasks able to continue after closing the tab per secondary reporting (see [rabbit OS3 capabilities](../../capabilities.md)), bounded by this rule in [rabbit OS3 safety and privacy](../../safety-and-privacy.md): approval gates — terminal commands, deletion/overwrite, sending, paying and widening a connected computer's access require your explicit yes.

NOT VERIFIED: terms were reported in Sep 2026 as technical preview/beta, not for production/regulated/safety-critical use; current status is NOT VERIFIED. Confirm the relevant entitlement, limit or behaviour in your own rabbit OS3 account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure mode to watch

If OS3 cannot show the evidence above, treat the task as not done: stop, preserve what exists, and re-brief with the machine, folder, approval gate and evidence named explicitly.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.
