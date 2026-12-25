# Composite workflow: Household maintenance: inventory, schedule, reminders, records

> Unofficial community example. Exact availability of each capability varies
> by plan, region, connected accounts and permissions. Adapt the steps to
> your tools; keep the approval and verification points.

**Capabilities combined:** Documents + scheduling + shopping + tracking

## Scenario

Appliances, warranties and seasonal jobs are forgotten until something breaks expensively.

## Inputs to prepare

- The goal in one sentence, plus constraints: budget, deadline, audience
  and anything that must not happen.
- Access to the accounts or files involved, connected through official
  flows — never passwords or secret keys in chat.
- A decision rule for approvals: what may proceed automatically and what
  always waits for you.

## Steps

1. Inventory major items with purchase date, warranty end and manual location.
2. List recurring jobs by season with realistic time and cost estimates.
3. Schedule reminders ahead of due dates, not on them.
4. For each job, prepare a parts and tools list and compare prices before buying.
5. Record completion, cost and contractor details in one log.
6. Review annually: what to replace, service or stop doing.

## Approvals

Approving purchases and contractor bookings. Nothing that sends, publishes, books, pays, deletes or shares
should happen outside the approval rule you set at the start.

## Failure handling

- **Warranty about to expire:** schedule a check before it lapses.
- **Contractor quote seems high:** get a second quote with the same written scope.
- **Reminder fatigue:** batch small jobs into one weekend list.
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
