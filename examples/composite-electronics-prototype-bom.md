# Composite workflow: Build an electronics prototype with a costed bill of materials

> Unofficial community example. Exact availability of each capability varies
> by plan, region, connected accounts and permissions. Adapt the steps to
> your tools; keep the approval and verification points.

**Capabilities combined:** Documents + spreadsheet + shopping + code

## Scenario

An electronics prototype needs schematic discipline, component availability, power budgeting and test steps before boards are ordered.

## Inputs to prepare

- Function specification, power source and enclosure constraints.
- Components on hand, tools and test equipment.
- Budget, quantity and whether this becomes a product.
- Access to the accounts or files involved, connected through official
  flows — never passwords or secret keys in chat.
- A decision rule for approvals: what may proceed automatically and what
  always waits for you.

## Steps

1. Draw the schematic and calculate power and thermal margins.
2. Build a bill of materials with exact part numbers, alternates and stock checks.
3. Prototype on breadboard or dev boards and test each subsystem.
4. Order boards or parts only after the risky subsystem works.
5. Assemble, test against the specification, and log deviations.
6. Document build steps so a second unit matches the first.

## Approvals

Approving parts orders and any mains-voltage or battery work, which needs qualified care. Nothing that sends, publishes, books, pays, deletes or shares
should happen outside the approval rule you set at the start.

## Failure handling

- **Key part is out of stock:** use the pre-checked alternate, verify pinout differences.
- **Board has an error:** patch, log, and fix in revision two; do not reorder blindly.
- **It works on the bench only:** test in the enclosure, at temperature, on real power.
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
