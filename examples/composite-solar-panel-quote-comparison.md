# Composite workflow: Compare solar panel quotes on generation, cost and warranty

> Unofficial community example. Exact availability of each capability varies
> by plan, region, connected accounts and permissions. Adapt the steps to
> your tools; keep the approval and verification points.

**Capabilities combined:** Documents + spreadsheet + research + calendar

## Scenario

Solar quotes differ in panel count, generation estimates, battery size and warranties, making headline prices meaningless without normalising.

## Inputs to prepare

- Roof size, orientation, shading and annual electricity use from bills.
- Quotes received with equipment models and warranty terms.
- Grants, export tariffs and planning rules that apply locally.
- Access to the accounts or files involved, connected through official
  flows — never passwords or secret keys in chat.
- A decision rule for approvals: what may proceed automatically and what
  always waits for you.

## Steps

1. Normalise each quote: system size, estimated annual generation and assumptions used.
2. Check generation estimates against roof orientation and shading, flagging optimism.
3. Compare total cost, battery value, warranties and installer accreditation.
4. Model payback under conservative and optimistic energy prices separately.
5. Ask shortlisted installers the same written questions and record answers.
6. Decide, then track installation, certification and first export payments.

## Approvals

Approving the contract, deposit and any roof or electrical work. Nothing that sends, publishes, books, pays, deletes or shares
should happen outside the approval rule you set at the start.

## Failure handling

- **Generation estimate looks inflated:** ask for the calculation basis in writing.
- **Battery adds little value:** model with and without; buy the numbers, not the bundle.
- **Installer pressure tactics:** pause; a good quote survives a week of thought.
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
