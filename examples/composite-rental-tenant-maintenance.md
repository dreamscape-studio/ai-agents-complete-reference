# Composite workflow: Run rental property maintenance with tenants and contractors

> Unofficial community example. Exact availability of each capability varies
> by plan, region, connected accounts and permissions. Adapt the steps to
> your tools; keep the approval and verification points.

**Capabilities combined:** Email + calendar + documents + budget + photos

## Scenario

A landlord or tenant must track repairs, inspections, rent records and contractor visits without losing who promised what.

## Inputs to prepare

- Lease terms: parties, rent, deposit, notice periods and repair responsibilities.
- Property inventory, photos and appliance manuals or warranties.
- Contractor contacts and any open repair requests with dates.
- Access to the accounts or files involved, connected through official
  flows — never passwords or secret keys in chat.
- A decision rule for approvals: what may proceed automatically and what
  always waits for you.

## Steps

1. Log each issue with date reported, photos, urgency and who is responsible under the lease.
2. Draft tenant or landlord messages that state facts, access times and next steps.
3. Compare contractor quotes on scope, call-out fee, parts and guarantee, not headline price.
4. Schedule the visit, confirm access arrangements and add calendar holds for both sides.
5. File invoices, certificates and completion photos against the issue record.
6. Review monthly: open issues, expiring certificates and rent payment status.

## Approvals

Approving messages, contractor selection, spending and any access arrangement for the property. Nothing that sends, publishes, books, pays, deletes or shares
should happen outside the approval rule you set at the start.

## Failure handling

- **Responsibility is disputed:** quote the lease clause and suggest mediation or official guidance, not a legal ruling.
- **Contractor misses the visit:** record it, rebook, and keep the tenant informed the same day.
- **Emergency such as a leak:** prioritise making safe and contacting emergency services or the utility first.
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
