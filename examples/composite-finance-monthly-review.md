# Composite workflow: Monthly money review: statements, budget, subscriptions, goals

> Unofficial community example. Exact availability of each capability varies
> by plan, region, connected accounts and permissions. Adapt the steps to
> your tools; keep the approval and verification points.

**Capabilities combined:** Banking data + spreadsheets + documents + reminders

## Scenario

Money leaks through forgotten subscriptions and unreviewed categories; one monthly pass fixes it.

## Inputs to prepare

- The goal in one sentence, plus constraints: budget, deadline, audience
  and anything that must not happen.
- Access to the accounts or files involved, connected through official
  flows — never passwords or secret keys in chat.
- A decision rule for approvals: what may proceed automatically and what
  always waits for you.

## Steps

1. Gather statements or connected data for the month, read-only where possible.
2. Categorise spending and flag anything unrecognised immediately.
3. List subscriptions with last-used notes and renewal dates.
4. Compare with budget and goals.
5. name the two biggest variances and why.
6. Decide cancellations, transfers or adjustments explicitly.
7. Set reminders for renewals and bills before the next cycle.

## Approvals

Approving cancellations, transfers and any payment changes. Nothing that sends, publishes, books, pays, deletes or shares
should happen outside the approval rule you set at the start.

## Failure handling

- **Unrecognised transaction:** contact the bank through official channels first.
- **Categories are wrong:** fix rules, then re-run totals.
- **Income varies:** budget on a conservative baseline and sweep surplus deliberately.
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
