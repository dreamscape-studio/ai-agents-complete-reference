# Composite workflow: Take a 3D print project from model to finished object

> Unofficial community example. Exact availability of each capability varies
> by plan, region, connected accounts and permissions. Adapt the steps to
> your tools; keep the approval and verification points.

**Capabilities combined:** Design files + spreadsheet + shopping + documents

## Scenario

A useful 3D print needs correct dimensions, material choice, slicing settings, test fits and finishing, not just pressing print.

## Inputs to prepare

- Object purpose, measurements, tolerances and load or heat exposure.
- Printer, materials available and their properties.
- Deadline and whether the part must mate with existing hardware.
- Access to the accounts or files involved, connected through official
  flows — never passwords or secret keys in chat.
- A decision rule for approvals: what may proceed automatically and what
  always waits for you.

## Steps

1. Measure mating parts with calipers and record tolerances.
2. Choose material for strength, temperature and environment, not colour first.
3. Print a small test fit of critical interfaces before the full part.
4. Slice with settings recorded: orientation, walls, infill, supports.
5. Print, inspect, and log failures with settings that caused them.
6. Finish, fit, and archive the final model version with notes.

## Approvals

Approving material purchases and any safety-critical use of the printed part. Nothing that sends, publishes, books, pays, deletes or shares
should happen outside the approval rule you set at the start.

## Failure handling

- **Part does not fit:** adjust the model dimension, not the mating hardware.
- **Warping or adhesion failure:** change orientation, brim or enclosure before blaming filament.
- **Load-bearing doubt:** test to failure off the assembly or choose another process.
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
