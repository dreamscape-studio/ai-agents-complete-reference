# Composite workflow: Book club system: picks, schedule, notes, discussion

> Unofficial community example. Exact availability of each capability varies
> by plan, region, connected accounts and permissions. Adapt the steps to
> your tools; keep the approval and verification points.

**Capabilities combined:** Reading lists + calendar + email + documents

## Scenario

A book club thrives on good picks, fair scheduling and notes people actually read.

## Inputs to prepare

- The goal in one sentence, plus constraints: budget, deadline, audience
  and anything that must not happen.
- Access to the accounts or files involved, connected through official
  flows — never passwords or secret keys in chat.
- A decision rule for approvals: what may proceed automatically and what
  always waits for you.

## Steps

1. Collect member preferences and constraints: length, genres, content limits.
2. Build a candidate list with page counts and availability at libraries.
3. Vote or rotate picks with a published schedule.
4. Send reminders with reading milestones, not just the meeting date.
5. Prepare discussion questions from the book's themes.
6. Keep a club log: books, ratings, favourite quotes with page numbers.

## Approvals

Approving picks and member messages. Nothing that sends, publishes, books, pays, deletes or shares
should happen outside the approval rule you set at the start.

## Failure handling

- **Book unavailable:** choose the runner-up early.
- **Discussion dominated by a few voices:** use rounds and written first thoughts.
- **Spoilers:** agree a spoiler boundary per meeting.
- **Any step produces a surprising result:** stop the chain, inspect the
  source data, and resume from the last verified step rather than pushing
  on and compounding the error.

## Verification checklist

- [ ] Outputs checked against the original sources, not just summaries.
- [ ] Totals, dates, names and recipients verified character by character
      where they matter.
- [ ] Approvals recorded for every send, publish, booking or payment.
- [ ] Records saved where you can find them later (confirmations, logs,
      final files), with dates.
- [ ] Follow-up reminders or reviews scheduled, or explicitly not needed.

## Variations

- **Smaller:** run only the first half as a read-only report before
  committing to action steps.
- **Recurring:** turn the verified steps into a scheduled routine with the
  same approval gates, and review the routine monthly.
- **Team version:** assign each step an owner and require evidence at the
  handoff points, as in
  [agent-team review and merge](composite-agent-team-review-merge.md).

See also: [Workflows overview](../docs/05-workflows.md) ·
[Limits and safety](../docs/06-limits-and-safety.md) ·
[Connector guides](../docs/connectors/README.md)
