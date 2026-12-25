# Composite workflow: Plan a seasonal restaurant menu from costs, suppliers and feedback

> Unofficial community example. Exact availability of each capability varies
> by plan, region, connected accounts and permissions. Adapt the steps to
> your tools; keep the approval and verification points.

**Capabilities combined:** Spreadsheet + supplier email + documents + social feedback

## Scenario

A small restaurant wants a seasonal menu that is profitable, cookable with available staff and based on ingredients suppliers can actually deliver.

## Inputs to prepare

- Current menu with prices, food-cost targets and best and worst sellers.
- Supplier price lists, delivery days and minimum orders.
- Kitchen equipment, staffing levels and dietary requirements to cover.
- Access to the accounts or files involved, connected through official
  flows — never passwords or secret keys in chat.
- A decision rule for approvals: what may proceed automatically and what
  always waits for you.

## Steps

1. Analyse dish margins using ingredient costs, waste allowance and prep time.
2. Shortlist seasonal dishes that share ingredients to cut waste and stock lines.
3. Check supplier availability and price for every new ingredient before finalising.
4. Draft the menu with allergen information verified against recipes, not memory.
5. Plan a tasting, record feedback, and adjust portions or prices with evidence.
6. Publish the final menu and update ordering sheets and staff briefings together.

## Approvals

Approving prices, supplier orders, allergen statements and publication. Nothing that sends, publishes, books, pays, deletes or shares
should happen outside the approval rule you set at the start.

## Failure handling

- **Ingredient price spikes:** re-cost the dish and decide price, portion or removal explicitly.
- **Allergen data is incomplete:** hold the dish from the menu until verified.
- **A dish sells but loses money:** show the margin maths before keeping it for popularity.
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
