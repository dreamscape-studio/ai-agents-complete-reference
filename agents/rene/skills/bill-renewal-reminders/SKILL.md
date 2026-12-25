---
name: bill-renewal-reminders
description: "Bill Renewal Reminders skill."
---

# Bill and Renewal Reminders

[Rene overview](../../README.md) | [Skills](../README.md)

Set reminders ahead of bills and renewals so the user can act; Rene reminds and drafts, payment execution is not assumed.

Because Rene drafts and suggests before sensitive sends or changes, the approval step below is part of the method, not an afterthought.

## When to use it

Use this for the following job: Set reminders ahead of bills and renewals so the user can act; Rene reminds and drafts, payment execution is not assumed. Skip it for emergencies and for anything needing professional advice; Rene is a planning and drafting agent, not an emergency or medical service.

## Inputs to give Rene

- **Reminder:** trigger time, wording that prompts action, escalation and stop.

## Workflow

1. Tie the reminder to preparation or departure, not the event start
2. Write wording that names the next physical action
3. Cap the chain at two nudges plus a summary
4. Stop the chain the moment the task is done or dropped

## Approval gate

Anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. Read-only summaries and drafts may proceed alone.

## Pitfalls

- Reminder chains that nag identically until they are muted and then missed when it matters.
- Accepting a summary as evidence; check the calendar, thread, or confirmation yourself.

## Evidence of done

The chain timings, wording, and stop condition. If Rene cannot produce that, the task is not done, however confident the summary sounds.

## Example request

```text
Bill and Renewal Reminders: Set reminders ahead of bills and renewals so the user can act; Rene reminds and drafts, payment execution is not assumed. Show me the result as a short diff or list, flag anything uncertain, and wait for my approval before sending or scheduling anything.
```

## Worked example

Illustrative scenario (invented details): a month-end pile-up where three supplier invoices, a card charge and a renewal all land in the same week. The job: Set reminders ahead of bills and renewals so the user can act; Rene reminds and drafts, payment execution is not assumed.

- **Input — Trigger time:** the next 14 days only, then review.
- **Input — Wording that prompts action:** alert only, no draft or booking, until the first week proves precision.
- **Input — Escalation and stop:** as written in the brief, with anything missing flagged rather than assumed.

Run: Rene works the method in order — tie the reminder to preparation or departure, not the event start; then write wording that names the next physical action; then cap the chain at two nudges plus a summary. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): the chain timings, wording, and stop condition. In this scenario that arrives as an itemised list with amounts, dates and the running total against the ceiling, dated and checkable against the source in under a minute.

Boundary in play: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Tie the reminder to preparation or departure, not the event start" goes wrong in that the message/reminder step fires at the wrong time, to the wrong audience, or after the situation has already changed. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of bill and renewal reminders.
- **Failure:** Reminder chains that nag identically until they are muted and then missed when it matters. **Recovery:** name the exception or limit in the brief before the run, and check the evidence against the source afterwards — for bill and renewal reminders, against trigger time.
- **Failure:** A total is accepted even though the line items sum to a different amount (tax or a discount applied twice). **Recovery:** stop that item, show both figures side by side, and queue it for a human decision instead of forcing a match; here that means pausing bill and renewal reminders and confirming trigger time with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: the chain timings, wording, and stop condition.
- [ ] Inputs actually used were the ones named (trigger time; wording that prompts action; escalation and stop) — nothing extra was pulled in.
- [ ] Recompute at least one total by hand from its line items and compare it with the figure reported (for bill and renewal reminders, against trigger time).
- [ ] Confirm no duplicate exists by searching the ledger/account for the same amount within seven days (for bill and renewal reminders, against trigger time).
- [ ] Boundary held: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.
- [ ] Uncertain, skipped or guessed items in bill and renewal reminders are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- One ceiling counts everything — plan price, credits, top-ups and the purchase itself — so small charges cannot leak past the limit unnoticed — in bill and renewal reminders this protects the chain timings, wording, and stop condition.
- Drafts and proposals are the default output; paying, marking paid or confirming a purchase is a separate, explicitly approved step.
- Money movement stays approval-gated with the exact amount, recipient and account shown; a vague 'go ahead' from earlier in the thread does not cover a new amount.
- Skill-specific boundary for bill and renewal reminders: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.

## Capability grounding and NOT VERIFIED

Documented basis: chat and voice requests, summaries/artifacts, and task scheduling/management by text (Messages, WhatsApp or Telegram) (see [Rene capabilities](../../capabilities.md)), bounded by this rule in [Rene safety and privacy](../../safety-and-privacy.md): money ceilings — plan price and any credits count toward one ceiling you set, with pricing not clearly published.

NOT VERIFIED: terms describe Rene as new/experimental; features may change or be removed, and the full current feature set is NOT VERIFIED. Confirm the relevant entitlement, limit or behaviour in your own Rene account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

---
Original writing for this unofficial reference under the repository MIT licence. Not affiliated with Rene or its maker; official sources win on conflict. Checked 2026-12-25.
