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

---
Original writing for this unofficial reference under the repository MIT licence. Not affiliated with Rene or its maker; official sources win on conflict. Checked 2026-12-25.
