---
name: rabbit-os3-messages-approval-gate
description: Messages approval gate for rabbit OS3 — use when approvals arrive over Messages (iMessage/RCS/SMS reported).
---

# rabbit OS3 skill — Messages approval gate

[rabbit OS3 reference](../../README.md) | [Category index](../README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../../sources.md).

## When to use

Use this skill when approvals arrive over Messages (iMessage/RCS/SMS reported).

## Procedure

1. Require the approval request to restate amount, recipient and deadline
2. Reply with an explicit yes plus the amount
3. Verify the result later in the workspace

## Boundary

A bare 'ok' never approves money, bookings or sends.

## Evidence of done

Approval thread showing amount, recipient and your explicit yes.

## Worked example

Illustrative scenario (invented details): a thread where a contractor has gone quiet for four days and a decision is blocking two other people. The job: Approvals arrive over Messages (iMessage/RCS/SMS reported).

- **Input — Connected computer for messages approval gate:** the work laptop only; the home desktop and any shared machine stay out of scope.
- **Input — Starting point named in the procedure:** "Require the approval request to restate amount, recipient and deadline" — read-only inspection first, writes only after approval.
- **Input — Approval gate:** explicit yes per write/delete/install step; a blanket yes at the start does not cover later steps.

Run: rabbit OS3 works the method in order — require the approval request to restate amount, recipient and deadline; then reply with an explicit yes plus the amount; then verify the result later in the workspace.

Output (evidence of done): approval thread showing amount, recipient and your explicit yes. In this scenario that arrives as the exact draft text plus who it goes to and what decision it asks for, dated and checkable against the source in under a minute.

Boundary in play: a bare 'ok' never approves money, bookings or sends. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Reply with an explicit yes plus the amount" goes wrong in that the message/reminder step fires at the wrong time, to the wrong audience, or after the situation has already changed. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of messages approval gate.
- **Failure:** Context from one thread leaks into a message to a different person. **Recovery:** name the recipient and the source thread in the brief, and read the draft as if you were the recipient before approving; here that means pausing messages approval gate and confirming connected computer for messages approval gate with the owner before continuing.
- **Failure:** A sensitive topic is raised in a channel where the wrong audience can see it. **Recovery:** check the audience of the channel before drafting, and move the topic to a private channel if anyone unintended is present; for messages approval gate, re-check connected computer for messages approval gate against the source before re-running.

## Verification checklist

- [ ] Evidence exists and matches the brief: approval thread showing amount, recipient and your explicit yes.
- [ ] Inputs actually used were the ones named (connected computer for messages approval gate; starting point named in the procedure; approval gate) — nothing extra was pulled in.
- [ ] Confirm the send actually happened (or deliberately did not) in the thread itself, not from a summary (for messages approval gate, against connected computer for messages approval gate).
- [ ] Read the exact final draft once as the recipient: recipient, commitment, date and tone all as intended (for messages approval gate, against connected computer for messages approval gate).
- [ ] Boundary held: a bare 'ok' never approves money, bookings or sends.
- [ ] Uncertain, skipped or guessed items in messages approval gate are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Nothing is sent in your name without your explicit yes on the exact text; silence or an emoji is not approval — in messages approval gate this protects approval thread showing amount, recipient and your explicit yes.
- Chasing stops at the ceiling you set — frequency, tone and final step are decided before the first message, not improvised.
- Private details from other threads, health or money context, and third-party personal data stay out of drafts unless you put them there.
- Skill-specific boundary for messages approval gate: a bare 'ok' never approves money, bookings or sends.

## Capability grounding and NOT VERIFIED

Grounding: [rabbit OS3 capabilities](../../capabilities.md) documents work with local files, software and terminal tools through the rabbit agent on Windows, macOS and Linux; [rabbit OS3 safety and privacy](../../safety-and-privacy.md) sets this boundary: approval gates — terminal commands, deletion/overwrite, sending, paying and widening a connected computer's access require your explicit yes. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: the official r1 page warns AI output may be inaccurate; do not rely on it for legal, medical, financial or safety decisions. Confirm the relevant entitlement, limit or behaviour in your own rabbit OS3 account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure mode to watch

If OS3 cannot show the evidence above, treat the task as not done: stop, preserve what exists, and re-brief with the machine, folder, approval gate and evidence named explicitly.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.
