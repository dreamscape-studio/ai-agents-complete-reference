# Composite workflow: Weekly operations rhythm for a small business

> Unofficial community example. Exact availability of each capability varies
> by plan, region, connected accounts and permissions. Adapt the steps to
> your tools; keep the approval and verification points.

**Capabilities combined:** Email + calendar + accounting + inventory + tasks

## Scenario

Orders, bills, stock and customer mail need one weekly pass so nothing slips.

## Inputs to prepare

- The goal in one sentence, plus constraints: budget, deadline, audience
  and anything that must not happen.
- Access to the accounts or files involved, connected through official
  flows — never passwords or secret keys in chat.
- A decision rule for approvals: what may proceed automatically and what
  always waits for you.

## Steps

1. Pull the week's orders, refunds and outstanding invoices into one summary.
2. Check low stock against sales pace and draft a reorder list.
3. Triage customer mail into urgent, routine and marketing.
4. Review upcoming bills, tax dates and subscription renewals.
5. Draft customer replies and supplier orders for approval.
6. Write a one-page week summary: money in, money out, risks, next week priorities.

## Approvals

Approving payments, supplier orders and customer-facing sends. Nothing that sends, publishes, books, pays, deletes or shares
should happen outside the approval rule you set at the start.

## Failure handling

- **Numbers disagree between systems:** reconcile before acting on either.
- **Supplier delay:** warn affected customers early with options.
- **Cash is tight:** prioritise payroll, tax and critical suppliers explicitly.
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
