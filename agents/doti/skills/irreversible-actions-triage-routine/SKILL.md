---
name: doti-irreversible-actions-triage-routine
description: "Irreversible Action Review: Triage Routine for Doti, grounded in documented capabilities checked 2026-12-25."
---

# Irreversible Action Review: Triage Routine

[Doti overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for triage routine work centred on irreversible action review. Documented basis: some actions cannot be undone once executed. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Your personal list of irreversible actions
- Confirmation format for each
- Cooling-off rule for large commitments
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Write the list before connecting accounts
2. Require exact recipient, amount and wording at the gate
3. Review every irreversible action weekly

## Guardrails specific to this skill
- Design against: A sent message or submitted form that cannot be recalled.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Irreversible actions always wait for a fresh explicit yes. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Gate log with exact texts you approved. Check it against the source system, not against Doti's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: A sent message or submitted form that cannot be recalled.
- NOT VERIFIED: models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability.


## Worked example

**Input.** You message Doti: "Set this up as a persistent task: triage routine work centred on irreversible action review. One-sentence outcome, deadline Sunday 25 April evening, explicit ceiling, and it pauses at needs-review before anything consequential. Show me the brief back before starting."

**Run.** For triage routine work centred on irreversible action review, Doti works the skill in order: (1) Write the list before connecting accounts; (2) Require exact recipient, amount and wording at the gate; (3) Review every irreversible action weekly. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back the task record itself: outcome, state (in-progress/needs-review/done), ceiling, deadline with timezone, and the evidence attached at close, tied to this job (triage routine work centred on irreversible action review), plus a plain statement of anything still open. That matches this skill's evidence bar: Gate log with exact texts you approved. Check it against the source system, not against Doti's own summary of itself.

## Failure modes and recovery

- **A sent message or submitted form that cannot be recalled — the named risk for irreversible action review: triage routine.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **Parallel or queued tasks collide on the same file, account, or recipient and overwrite each other's state.** Recovery: Give each task exclusive scope (paths, accounts, recipients) and a single integration point that merges results in order.
- **Alert fatigue: minor changes fire so often that the one important alert is ignored.** Recovery: Raise the threshold, batch minor changes into a digest, and review alert volume after the first week.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in irreversible action review: triage routine, that means 'triage routine work centred on irreversible action review' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Open the task record and match state, ceiling, and deadline against the brief you approved.
- [ ] Check the attached evidence at its source (link, diff, receipt), not the task's own summary of itself.
- [ ] Evidence for irreversible action review: triage routine is present and checked at the source: Gate log with exact texts you approved.
- [ ] Inputs for irreversible action review: triage routine were confirmed before starting, in particular: Your personal list of irreversible actions.
- [ ] The approval gate held: nothing in irreversible action review: triage routine was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Delegation does not delegate accountability: the approval gate for send/book/buy/widen stays with you however the task is routed.
- A standing rule created by one task is reviewed before it governs the next ten.
- A task brief never contains secrets; credentials live in the platform's vault/connect flow, referenced, not pasted.
- Doti-specific, applied to irreversible action review: triage routine: Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.
- A watcher observes; it does not act. Any send/book/buy triggered by an alert still needs your explicit yes.

## Capability grounding

For irreversible action review: triage routine (triage routine work centred on irreversible action review), this skill rests on documented Doti capability: scheduled routines (for example a 7 AM weekday headline roundup) and persistent memory of preferences, people and projects until deleted or expired (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Doti. Doti is a hosted service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability. Confirm against official sources before relying on them.
