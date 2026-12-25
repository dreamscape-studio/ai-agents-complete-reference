---
name: rabbit-os3-memory-correction-session
description: Memory correction session for rabbit OS3 — use when OS3 remembers something wrong about you.
---

# rabbit OS3 skill — Memory correction session

[rabbit OS3 reference](../../README.md) | [Category index](../README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../../sources.md).

## When to use

Use this skill when OS3 remembers something wrong about you.

## Procedure

1. Ask for a memory list by topic
2. Correct or delete item by item
3. Ask it to repeat the corrected version back

## Boundary

Deletion is confirmed explicitly; a vague 'forgotten' is not evidence.

## Evidence of done

Corrected memory list with deletions confirmed.

## Worked example

Illustrative scenario (invented details): correcting a wrong 'fact' the agent has been confidently reusing for weeks. The job: OS3 remembers something wrong about you.

- **Input — Connected computer for memory correction session:** the work laptop only; the home desktop and any shared machine stay out of scope.
- **Input — Starting point named in the procedure:** "Ask for a memory list by topic" — read-only inspection first, writes only after approval.
- **Input — Approval gate:** explicit yes per write/delete/install step; a blanket yes at the start does not cover later steps.

Run: rabbit OS3 works the method in order — ask for a memory list by topic; then correct or delete item by item; then ask it to repeat the corrected version back.

Output (evidence of done): corrected memory list with deletions confirmed. In this scenario that arrives as an export file plus a list of topics deliberately excluded from memory, dated and checkable against the source in under a minute.

Boundary in play: deletion is confirmed explicitly; a vague 'forgotten' is not evidence. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Correct or delete item by item" goes wrong in that the destructive step catches items outside the intended set because the selection rule matched more than expected. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of memory correction session.
- **Failure:** There is no export, so leaving the service means losing everything it learned. **Recovery:** export memory/notes on a schedule and keep the copy somewhere you control; here that means pausing memory correction session and confirming connected computer for memory correction session with the owner before continuing.
- **Failure:** A wrong or outdated preference is stored and then applied everywhere, compounding the error. **Recovery:** correct at the source, ask what else was derived from it, and re-check the next few outputs; for memory correction session, re-check connected computer for memory correction session against the source before re-running.

## Verification checklist

- [ ] Evidence exists and matches the brief: corrected memory list with deletions confirmed.
- [ ] Inputs actually used were the ones named (connected computer for memory correction session; starting point named in the procedure; approval gate) — nothing extra was pulled in.
- [ ] Check that an excluded topic really is absent by asking about it directly (for memory correction session, against connected computer for memory correction session).
- [ ] Confirm an export exists, is recent, and opens correctly (for memory correction session, against connected computer for memory correction session).
- [ ] Boundary held: deletion is confirmed explicitly; a vague 'forgotten' is not evidence.
- [ ] Uncertain, skipped or guessed items in memory correction session are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Corrections replace, not accumulate: an old wrong fact left beside the new one will resurface — in memory correction session this protects corrected memory list with deletions confirmed.
- Decide in advance which topics are never stored — health, money, family, credentials — and enforce the exclusion list.
- Notes about other people stay minimal and factual; they are your working memory, not a dossier to share.
- Skill-specific boundary for memory correction session: deletion is confirmed explicitly; a vague 'forgotten' is not evidence.

## Capability grounding and NOT VERIFIED

Grounding: [rabbit OS3 capabilities](../../capabilities.md) documents persistent memory/context and skills, with longer tasks able to continue after closing the tab per secondary reporting; [rabbit OS3 safety and privacy](../../safety-and-privacy.md) sets this boundary: approval gates — terminal commands, deletion/overwrite, sending, paying and widening a connected computer's access require your explicit yes. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: terms were reported in Sep 2026 as technical preview/beta, not for production/regulated/safety-critical use; current status is NOT VERIFIED. Confirm the relevant entitlement, limit or behaviour in your own rabbit OS3 account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure mode to watch

If OS3 cannot show the evidence above, treat the task as not done: stop, preserve what exists, and re-brief with the machine, folder, approval gate and evidence named explicitly.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.
