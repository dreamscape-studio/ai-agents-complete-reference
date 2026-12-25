---
name: agent-handoff-packet
description: "Agent Handoff Packet skill."
---

# Agent Handoff Packet

[Rene overview](../../README.md) | [Skills](../README.md)

Package a task so another person or another agent can pick it up: goal, constraints, evidence, and approval limits; direct agent-to-agent protocol support is NOT VERIFIED.

Keep the thread self-contained: state the goal, the constraints, and what evidence proves it is done, in the same conversation.

> **NOT VERIFIED.** The point flagged in this page could not be confirmed from official/public sources checked 2026-12-25. Verify in the app or with Rene support before relying on it.

## When to use it

Use this for the following job: Package a task so another person or another agent can pick it up: goal, constraints, evidence, and approval limits; direct agent-to-agent protocol support is NOT VERIFIED. Skip it for emergencies and for anything needing professional advice; Rene is a planning and drafting agent, not an emergency or medical service.

## Inputs to give Rene

- **Agent:** task packet contents, approval limits, evidence required.

## Workflow

1. Package goal, constraints, and evidence of done
2. State what the receiver may decide alone
3. Name the approval gate that stays with the user
4. Agree how completion is reported back

## Approval gate

Anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. Read-only summaries and drafts may proceed alone.

## Pitfalls

- Assuming direct agent-to-agent transfer exists; that protocol support is NOT VERIFIED, so the packet must work for a human too.
- Accepting a summary as evidence; check the calendar, thread, or confirmation yourself.

## Evidence of done

A self-contained packet a person or agent could execute. If Rene cannot produce that, the task is not done, however confident the summary sounds.

## Example request

```text
Agent Handoff Packet: Package a task so another person or another agent can pick it up: goal, constraints, evidence, and approval limits; direct agent-to-agent protocol support is NOT VERIFIED. Show me the result as a short diff or list, flag anything uncertain, and wait for my approval before sending or scheduling anything.
```

## Worked example

Illustrative scenario (invented details): a overloaded fortnight where something has to give, but everything looks important. The job: Package a task so another person or another agent can pick it up: goal, constraints, evidence, and approval limits; direct agent-to-agent protocol support is NOT VERIFIED.

- **Input — Task packet contents:** as written in the brief, with anything missing flagged rather than assumed.
- **Input — Approval limits:** a ceiling of $120 including fees and top-ups.
- **Input — Evidence required:** confirmation number plus a screenshot/link that can be checked in under a minute.

Run: Rene works the method in order — package goal, constraints, and evidence of done; then state what the receiver may decide alone; then name the approval gate that stays with the user. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): a self-contained packet a person or agent could execute. In this scenario that arrives as a realistic week shape with buffers and the first thing to drop if it slips, dated and checkable against the source in under a minute.

Boundary in play: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Assuming direct agent-to-agent transfer exists; that protocol support is NOT VERIFIED, so the packet must work for a human too. **Recovery:** name the exception or limit in the brief before the run, and check the evidence against the source afterwards — for agent handoff packet, against task packet contents.
- **Failure:** A review becomes a guilt inventory instead of a decision tool. **Recovery:** keep the review to facts, decisions and next actions; carry-overs get a reason and a new date or are dropped; here that means pausing agent handoff packet and confirming task packet contents with the owner before continuing.
- **Failure:** The plan is built on best-case timings and collapses at the first delay. **Recovery:** plan from worst realistic timings, keep one buffer block unbooked, and decide in advance what drops first; here that means pausing agent handoff packet and confirming task packet contents with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: a self-contained packet a person or agent could execute.
- [ ] Inputs actually used were the ones named (task packet contents; approval limits; evidence required) — nothing extra was pulled in.
- [ ] Verify unconfirmed items are marked as such, not presented as settled (for agent handoff packet, against task packet contents).
- [ ] Confirm the cut list is explicit and the remaining load fits the hours available (for agent handoff packet, against task packet contents).
- [ ] Boundary held: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.
- [ ] Uncertain, skipped or guessed items in agent handoff packet are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Plans affecting other people, money or bookings are proposals until approved/confirmed by those involved — in agent handoff packet this protects a self-contained packet a person or agent could execute.
- Personal context used for planning stays private; shared versions contain only what others need.
- Rest and recovery are planned commitments, not the residue after everything else.
- Skill-specific boundary for agent handoff packet: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.

## Capability grounding and NOT VERIFIED

Documented basis: chat and voice requests, summaries/artifacts, and task scheduling/management by text (Messages, WhatsApp or Telegram) (see [Rene capabilities](../../capabilities.md)), bounded by this rule in [Rene safety and privacy](../../safety-and-privacy.md): approval gates — sending in your name, writing to the calendar and changing plans for other people wait for your explicit yes.

NOT VERIFIED: terms describe Rene as new/experimental; features may change or be removed, and the full current feature set is NOT VERIFIED. Confirm the relevant entitlement, limit or behaviour in your own Rene account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

---
Original writing for this unofficial reference under the repository MIT licence. Not affiliated with Rene or its maker; official sources win on conflict. Checked 2026-12-25.
