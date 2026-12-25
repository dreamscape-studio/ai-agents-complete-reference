# Composite workflow: Keep stock accurate and reorder before running out

> Unofficial community example. Exact availability of each capability varies
> by plan, region, connected accounts and permissions. Adapt the steps to
> your tools; keep the approval and verification points.

**Capabilities combined:** Spreadsheet + supplier email + calendar + budget

## Scenario

A shop or workshop loses sales to stockouts and cash to overstock because counts, lead times and reorder points live in different places.

## Inputs to prepare

- Product list with SKUs, suppliers, lead times and minimum orders.
- Recent sales or usage rate per item and storage capacity.
- Budget ceiling and who may approve orders.
- Access to the accounts or files involved, connected through official
  flows — never passwords or secret keys in chat.
- A decision rule for approvals: what may proceed automatically and what
  always waits for you.

## Steps

1. Count stock physically and reconcile against records, investigating big gaps.
2. Set a reorder point per item from usage rate and supplier lead time.
3. Generate a reorder list with quantities that respect minimums and storage.
4. Compare supplier totals including delivery before ordering.
5. On delivery, check quantities against the order before shelving.
6. Review monthly: stockouts, dead stock and accuracy of counts.

## Approvals

Approving every order and any write-off of damaged or missing stock. Nothing that sends, publishes, books, pays, deletes or shares
should happen outside the approval rule you set at the start.

## Failure handling

- **Count and record disagree:** recount before ordering; the record is not evidence.
- **Supplier delays:** reorder point review and a backup supplier for critical lines.
- **Dead stock grows:** discount, bundle or return before reordering similar lines.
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
