---
name: emergency-boundary-setting
description: "Emergency Boundary Setting skill."
---

# Emergency Boundary Setting

[Rene overview](../../README.md) | [Skills](../README.md)

State clearly that Rene is not an emergency service: what to do instead, who to contact, and which alerts must never wait for an agent.

Because Rene drafts and suggests before sensitive sends or changes, the approval step below is part of the method, not an afterthought.

## When to use it

Use this for the following job: State clearly that Rene is not an emergency service: what to do instead, who to contact, and which alerts must never wait for an agent. Skip it for emergencies and for anything needing professional advice; Rene is a planning and drafting agent, not an emergency or medical service.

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
Emergency Boundary Setting: State clearly that Rene is not an emergency service: what to do instead, who to contact, and which alerts must never wait for an agent. Show me the result as a short diff or list, flag anything uncertain, and wait for my approval before sending or scheduling anything.
```

## Worked example

Illustrative scenario (invented details): three background automations competing for the same allowance in a busy week. The job: State clearly that Rene is not an emergency service: what to do instead, who to contact, and which alerts must never wait for an agent.

- **Input — Task packet contents:** as written in the brief, with anything missing flagged rather than assumed.
- **Input — Approval limits:** a cap of $45, itemised afterwards.
- **Input — Evidence required:** confirmation number plus a screenshot/link that can be checked in under a minute.

Run: Rene works the method in order — package goal, constraints, and evidence of done; then state what the receiver may decide alone; then name the approval gate that stays with the user. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): a self-contained packet a person or agent could execute. In this scenario that arrives as a one-line status per automation: last run, next run, consumption against budget, dated and checkable against the source in under a minute.

Boundary in play: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Assuming direct agent-to-agent transfer exists; that protocol support is NOT VERIFIED, so the packet must work for a human too. **Recovery:** name the exception or limit in the brief before the run, and check the evidence against the source afterwards — for emergency boundary setting, against task packet contents.
- **Failure:** Two automations act on the same item and duplicate messages, entries or chases. **Recovery:** give each automation one canonical job and a suppression rule for items already handled; for emergency boundary setting, re-check task packet contents against the source before re-running.
- **Failure:** Allowance or credits are consumed by background work, leaving nothing for interactive tasks. **Recovery:** budget background work separately and review consumption weekly against the cap; here that means pausing emergency boundary setting and confirming task packet contents with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: a self-contained packet a person or agent could execute.
- [ ] Inputs actually used were the ones named (task packet contents; approval limits; evidence required) — nothing extra was pulled in.
- [ ] Review the last several firings and confirm each was a true positive worth acting on (for emergency boundary setting, against task packet contents).
- [ ] Check consumption (credits, allowance, messages sent) against the budget you set (for emergency boundary setting, against task packet contents).
- [ ] Boundary held: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.
- [ ] Uncertain, skipped or guessed items in emergency boundary setting are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Every automation has a named owner, a pause method and a review date; orphaned automations get switched off — in emergency boundary setting this protects a self-contained packet a person or agent could execute.
- Automations that send, spend or book carry the same approval gates as interactive work — background does not mean unsupervised.
- Trigger scope is the narrowest that catches the real event; broad watches over private accounts need explicit justification.
- Skill-specific boundary for emergency boundary setting: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.

## Capability grounding and NOT VERIFIED

Documented basis: chat and voice requests, summaries/artifacts, and task scheduling/management by text (Messages, WhatsApp or Telegram) (see [Rene capabilities](../../capabilities.md)), bounded by this rule in [Rene safety and privacy](../../safety-and-privacy.md): approval gates — sending in your name, writing to the calendar and changing plans for other people wait for your explicit yes.

NOT VERIFIED: paid pricing, free limits, credits and entitlements are not clearly published on the official website. Confirm the relevant entitlement, limit or behaviour in your own Rene account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

---
Original writing for this unofficial reference under the repository MIT licence. Not affiliated with Rene or its maker; official sources win on conflict. Checked 2026-12-25.
