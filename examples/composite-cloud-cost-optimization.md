# Composite workflow: Cut cloud costs without cutting reliability

> Unofficial community example. Exact availability of each capability varies
> by plan, region, connected accounts and permissions. Adapt the steps to
> your tools; keep the approval and verification points.

**Capabilities combined:** Billing data + spreadsheet + documents + calendar

## Scenario

Cloud bills grow through idle resources, oversized instances and forgotten storage; savings must be proven against usage, not vibes.

## Inputs to prepare

- Billing export by service, account and tag for three months.
- Workload owners and which systems are production-critical.
- Reserved or committed-use discounts already in place.
- Access to the accounts or files involved, connected through official
  flows — never passwords or secret keys in chat.
- A decision rule for approvals: what may proceed automatically and what
  always waits for you.

## Steps

1. Rank spend and start with the top five line items.
2. Find idle, oversized or orphaned resources with usage evidence.
3. Right-size in stages, watching performance and error metrics.
4. Add budgets, alerts and tagging rules so costs stay attributable.
5. Negotiate commitments only for stable, proven baseline usage.
6. Report savings realised versus forecast, monthly.

## Approvals

Approving resource changes, deletions and any commitment purchase. Nothing that sends, publishes, books, pays, deletes or shares
should happen outside the approval rule you set at the start.

## Failure handling

- **Owner of a resource is unknown:** tag, notify, snapshot before any deletion.
- **Right-sizing hurts performance:** revert that one change; keep the rest.
- **Savings forecast was optimistic:** report realised numbers and adjust the model.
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
