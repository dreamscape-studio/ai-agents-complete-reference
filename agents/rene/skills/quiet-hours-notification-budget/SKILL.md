---
name: quiet-hours-notification-budget
description: "Quiet Hours Notification Budget skill."
---

# Quiet Hours and Notification Budget

[Rene overview](../../README.md) | [Skills](../README.md)

Set quiet hours and a daily proactive-message budget so a messaging agent stays helpful instead of becoming another noisy app.

Keep the thread self-contained: state the goal, the constraints, and what evidence proves it is done, in the same conversation.

## When to use it

Use this for the following job: Set quiet hours and a daily proactive-message budget so a messaging agent stays helpful instead of becoming another noisy app. Skip it for emergencies and for anything needing professional advice; Rene is a planning and drafting agent, not an emergency or medical service.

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
Quiet Hours and Notification Budget: Set quiet hours and a daily proactive-message budget so a messaging agent stays helpful instead of becoming another noisy app. Show me the result as a short diff or list, flag anything uncertain, and wait for my approval before sending or scheduling anything.
```

## Worked example

Illustrative scenario (invented details): a month-end pile-up where three supplier invoices, a card charge and a renewal all land in the same week. The job: Set quiet hours and a daily proactive-message budget so a messaging agent stays helpful instead of becoming another noisy app.

- **Input — Task packet contents:** the current, dated version from Marina Dental, not last month's copy.
- **Input — Approval limits:** a ceiling of $120 including fees and top-ups.
- **Input — Evidence required:** confirmation number plus a screenshot/link that can be checked in under a minute.

Run: Rene works the method in order — package goal, constraints, and evidence of done; then state what the receiver may decide alone; then name the approval gate that stays with the user. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): a self-contained packet a person or agent could execute. In this scenario that arrives as an itemised list with amounts, dates and the running total against the ceiling, dated and checkable against the source in under a minute.

Boundary in play: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Assuming direct agent-to-agent transfer exists; that protocol support is NOT VERIFIED, so the packet must work for a human too. **Recovery:** name the exception or limit in the brief before the run, and check the evidence against the source afterwards — for quiet hours and notification budget, against task packet contents.
- **Failure:** A price, credit balance or ceiling quoted earlier has changed by the time the action runs. **Recovery:** re-read the current figure at action time and re-approve if it moved beyond the agreed tolerance; here that means pausing quiet hours and notification budget and confirming task packet contents with the owner before continuing.
- **Failure:** A payment destination or bank detail differs from the one on file. **Recovery:** treat any changed destination as a fraud signal: verify through a channel you already trust, never the message that announced the change; here that means pausing quiet hours and notification budget and confirming task packet contents with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: a self-contained packet a person or agent could execute.
- [ ] Inputs actually used were the ones named (task packet contents; approval limits; evidence required) — nothing extra was pulled in.
- [ ] Recompute at least one total by hand from its line items and compare it with the figure reported (for quiet hours and notification budget, against task packet contents).
- [ ] Confirm no duplicate exists by searching the ledger/account for the same amount within seven days (for quiet hours and notification budget, against task packet contents).
- [ ] Boundary held: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.
- [ ] Uncertain, skipped or guessed items in quiet hours and notification budget are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Drafts and proposals are the default output; paying, marking paid or confirming a purchase is a separate, explicitly approved step — in quiet hours and notification budget this protects a self-contained packet a person or agent could execute.
- Money movement stays approval-gated with the exact amount, recipient and account shown; a vague 'go ahead' from earlier in the thread does not cover a new amount.
- One ceiling counts everything — plan price, credits, top-ups and the purchase itself — so small charges cannot leak past the limit unnoticed.
- Skill-specific boundary for quiet hours and notification budget: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.

## Capability grounding and NOT VERIFIED

This skill relies on drafting messages and next steps for review before sensitive actions, as documented in [Rene capabilities](../../capabilities.md). The governing rule from [Rene safety and privacy](../../safety-and-privacy.md) is: approval gates — sending in your name, writing to the calendar and changing plans for other people wait for your explicit yes.

NOT VERIFIED: terms describe Rene as new/experimental; features may change or be removed, and the full current feature set is NOT VERIFIED. Confirm the relevant entitlement, limit or behaviour in your own Rene account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

---
Original writing for this unofficial reference under the repository MIT licence. Not affiliated with Rene or its maker; official sources win on conflict. Checked 2026-12-25.
