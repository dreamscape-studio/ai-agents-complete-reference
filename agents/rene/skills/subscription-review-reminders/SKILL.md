---
name: subscription-review-reminders
description: "Subscription Review Reminders skill."
---

# Subscription Review Reminders

[Rene overview](../../README.md) | [Skills](../README.md)

Schedule periodic subscription reviews with cost, last use, and a keep-or-cancel decision prompt before renewal dates.

This uses Rene's documented surface: connected calendar, chosen Apple Health categories, and email, notes, reminders, travel changes, and follow-ups per its FAQ.

## When to use it

Use this for the following job: Schedule periodic subscription reviews with cost, last use, and a keep-or-cancel decision prompt before renewal dates. Skip it for emergencies and for anything needing professional advice; Rene is a planning and drafting agent, not an emergency or medical service.

## Inputs to give Rene

- **Reminder:** trigger time, wording that prompts action, escalation and stop.
- **Cost:** monthly ceiling, what counts toward it, renewal dates.

## Workflow

1. Tie the reminder to preparation or departure, not the event start
2. Write wording that names the next physical action
3. Cap the chain at two nudges plus a summary
4. Stop the chain the moment the task is done or dropped
5. Total plan, credits, and purchases against one ceiling
6. Ask for cost estimates before expensive tasks
7. Review before renewal, not after the charge
8. Verify current pricing at checkout, since published pricing is NOT VERIFIED

## Approval gate

Anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. Read-only summaries and drafts may proceed alone.

## Pitfalls

- Reminder chains that nag identically until they are muted and then missed when it matters.
- Watching the plan price while credits and agent-made purchases quietly exceed it.
- Accepting a summary as evidence; check the calendar, thread, or confirmation yourself.

## Evidence of done

The chain timings, wording, and stop condition. If Rene cannot produce that, the task is not done, however confident the summary sounds.

## Example request

```text
Subscription Review Reminders: Schedule periodic subscription reviews with cost, last use, and a keep-or-cancel decision prompt before renewal dates. Show me the result as a short diff or list, flag anything uncertain, and wait for my approval before sending or scheduling anything.
```

## Worked example

Illustrative scenario (invented details): a small studio closing its books on the last Friday of the month, with one disputed charge in the mix. The job: Schedule periodic subscription reviews with cost, last use, and a keep-or-cancel decision prompt before renewal dates.

- **Input — Trigger time:** every Monday 09:00, plus a manual run on request.
- **Input — Wording that prompts action:** alert only, no draft or booking, until the first week proves precision.
- **Input — Escalation and stop:** the current, dated version from Alder & Co., not last month's copy.
- **Input — Monthly ceiling:** $300 for the month across plan, credits, top-ups and purchases.

Run: Rene works the method in order — tie the reminder to preparation or departure, not the event start; then write wording that names the next physical action; then cap the chain at two nudges plus a summary. The remaining steps (5 more) run only after that checkpoint.

Output (evidence of done): the chain timings, wording, and stop condition. In this scenario that arrives as a short table of charges/entries with duplicates and exceptions flagged separately, dated and checkable against the source in under a minute.

Boundary in play: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Tie the reminder to preparation or departure, not the event start" goes wrong in that the message/reminder step fires at the wrong time, to the wrong audience, or after the situation has already changed. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of subscription review reminders.
- **Failure:** Reminder chains that nag identically until they are muted and then missed when it matters. **Recovery:** name the exception or limit in the brief before the run, and check the evidence against the source afterwards — for subscription review reminders, against trigger time.
- **Failure:** A duplicate of an already-recorded charge is entered again under a slightly different description. **Recovery:** search by amount plus date before creating anything new; if a near-match exists, link to it and ask; in subscription review reminders specifically, compare the result with the evidence expected (the chain timings, wording, and stop condition) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: the chain timings, wording, and stop condition.
- [ ] Inputs actually used were the ones named (trigger time; wording that prompts action; escalation and stop) — nothing extra was pulled in.
- [ ] Recompute at least one total by hand from its line items and compare it with the figure reported (for subscription review reminders, against trigger time).
- [ ] Check the final balance or remaining credit against the ceiling you set, not against the agent's summary (for subscription review reminders, against trigger time).
- [ ] Boundary held: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.
- [ ] Uncertain, skipped or guessed items in subscription review reminders are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- One ceiling counts everything — plan price, credits, top-ups and the purchase itself — so small charges cannot leak past the limit unnoticed — in subscription review reminders this protects the chain timings, wording, and stop condition.
- Money movement stays approval-gated with the exact amount, recipient and account shown; a vague 'go ahead' from earlier in the thread does not cover a new amount.
- Drafts and proposals are the default output; paying, marking paid or confirming a purchase is a separate, explicitly approved step.
- Skill-specific boundary for subscription review reminders: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.

## Capability grounding and NOT VERIFIED

Documented basis: calendar availability checks and adding agreed plans (see [Rene capabilities](../../capabilities.md)), bounded by this rule in [Rene safety and privacy](../../safety-and-privacy.md): money ceilings — plan price and any credits count toward one ceiling you set, with pricing not clearly published.

NOT VERIFIED: terms describe Rene as new/experimental; features may change or be removed, and the full current feature set is NOT VERIFIED. Confirm the relevant entitlement, limit or behaviour in your own Rene account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

---
Original writing for this unofficial reference under the repository MIT licence. Not affiliated with Rene or its maker; official sources win on conflict. Checked 2026-12-25.
