---
name: delegated-access-scoping
description: "Delegated Access Scoping skill."
---

# Delegated Access Scoping

[Rene overview](../../README.md) | [Skills](../README.md)

Grant email, calendar, or health access in narrow, purpose-bound scopes with a revocation path recorded before the connection is made.

Because Rene drafts and suggests before sensitive sends or changes, the approval step below is part of the method, not an afterthought.

> **Health limit.** This page is general scheduling information only. It is not medical advice, diagnosis, or treatment, and Rene is not a substitute for a qualified health professional. For symptoms, emergencies, or personal health decisions, contact a professional or emergency services directly.

## When to use it

Use this for the following job: Grant email, calendar, or health access in narrow, purpose-bound scopes with a revocation path recorded before the connection is made. Skip it for emergencies and for anything needing professional advice; Rene is a planning and drafting agent, not an emergency or medical service.

## Inputs to give Rene

- **Email:** which senders matter, decision deadline, tone examples that sound like you.
- **Calendar:** date window, timezone, minimum gap and buffers.

## Workflow

1. Separate decision-needed mail from information-only mail
2. Attach sender, deadline, and one-line summary to each decision
3. Draft replies without sending
4. Present the shortlist in deadline order
5. Read availability with buffers applied, not raw gaps
6. Label every time with its timezone
7. Flag tentative and recurring items separately
8. Offer concrete slots rather than open-ended availability

## Approval gate

Anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. Read-only summaries and drafts may proceed alone.

## Pitfalls

- Letting drafts go out unreviewed because the first ten were fine; sensitivity, not volume, sets the gate.
- Quoting free time that vanishes once travel and transition buffers are added.
- Accepting a summary as evidence; check the calendar, thread, or confirmation yourself.

## Evidence of done

The decision shortlist with drafts held for approval. If Rene cannot produce that, the task is not done, however confident the summary sounds.

## Example request

```text
Delegated Access Scoping: Grant email, calendar, or health access in narrow, purpose-bound scopes with a revocation path recorded before the connection is made. Show me the result as a short diff or list, flag anything uncertain, and wait for my approval before sending or scheduling anything.
```

## Worked example

Illustrative scenario (invented details): connecting a second mailbox and a calendar to an agent that already has one account, without widening access by accident. The job: Grant email, calendar, or health access in narrow, purpose-bound scopes with a revocation path recorded before the connection is made.

- **Input — Which senders matter:** Maya Chen at Kite Logistics, reached through the address/number already on file.
- **Input — Decision deadline:** Friday 17:00 Europe/London, hard cutoff.
- **Input — Tone examples that sound like you:** short bullet list, plain language, no jargon, decisions first.
- **Input — Date window:** every Monday 09:00, plus a manual run on request.

Run: Rene works the method in order — separate decision-needed mail from information-only mail; then attach sender, deadline, and one-line summary to each decision; then draft replies without sending. The remaining steps (5 more) run only after that checkpoint.

Output (evidence of done): the decision shortlist with drafts held for approval. In this scenario that arrives as a before/after list of connections and scopes, with dormant items flagged, dated and checkable against the source in under a minute.

Boundary in play: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Attach sender, deadline, and one-line summary to each decision" goes wrong in that the extraction step silently misses or misreads a field (a date in an attachment, a negated clause, a second page). **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of delegated access scoping.
- **Failure:** Letting drafts go out unreviewed because the first ten were fine; sensitivity, not volume, sets the gate. **Recovery:** name the exception or limit in the brief before the run, and check the evidence against the source afterwards — for delegated access scoping, against which senders matter.
- **Failure:** A sign-in prompt or approval request is actually phishing dressed as the service. **Recovery:** reach the service through its known address/app yourself; never approve a sign-in you did not just initiate; for delegated access scoping, re-check which senders matter against the source before re-running.

## Verification checklist

- [ ] Evidence exists and matches the brief: the decision shortlist with drafts held for approval.
- [ ] Inputs actually used were the ones named (which senders matter; decision deadline; tone examples that sound like you) — nothing extra was pulled in.
- [ ] Confirm a revoked connection actually fails when tested, rather than trusting the settings screen (for delegated access scoping, against which senders matter).
- [ ] Open an exported file and confirm it contains the records you would need if the service vanished (for delegated access scoping, against which senders matter).
- [ ] Boundary held: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.
- [ ] Uncertain, skipped or guessed items in delegated access scoping are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Passwords, one-time codes and recovery keys never go into chat, prompts or shared documents — in delegated access scoping this protects the decision shortlist with drafts held for approval.
- Least privilege by default: read-only before write, one account at a time, narrow scopes, revoke what you stop using.
- Keep your own register of what is connected and your own copies of critical records, so exit is always possible.
- Skill-specific boundary for delegated access scoping: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.

## Capability grounding and NOT VERIFIED

Grounding: [Rene capabilities](../../capabilities.md) documents Apple Health categories you choose to share (sleep, steps, workouts, heart rate); [Rene safety and privacy](../../safety-and-privacy.md) sets this boundary: least privilege applied to health data — one Apple Health category at a time, minimised before anything is shared. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: features vary by platform, plan, region, device permissions and connected accounts — confirm in your own account. Confirm the relevant entitlement, limit or behaviour in your own Rene account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

---
Original writing for this unofficial reference under the repository MIT licence. Not affiliated with Rene or its maker; official sources win on conflict. Checked 2026-12-25.
