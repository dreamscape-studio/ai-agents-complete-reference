# Composite workflow: Plan meals and groceries to a weekly budget

> Unofficial community example. Exact availability of each capability varies
> by plan, region, connected accounts and permissions. Adapt the steps to
> your tools; keep the approval and verification points.

**Capabilities combined:** Recipes + shopping + spreadsheet + calendar

## Scenario

Weekly food spending leaks through impulse buys, waste and forgotten ingredients; a plan tied to a list and budget fixes most of it.

## Inputs to prepare

- Household size, dietary needs, allergies and cooking time on weeknights.
- Weekly budget, usual shops and loyalty or delivery options.
- Pantry and freezer inventory before planning.
- Access to the accounts or files involved, connected through official
  flows — never passwords or secret keys in chat.
- A decision rule for approvals: what may proceed automatically and what
  always waits for you.

## Steps

1. Plan meals around inventory first, then seasonal and offer ingredients.
2. Write one shopping list grouped by shop section, with quantities.
3. Compare basket totals including delivery or travel, not item prices alone.
4. Schedule batch cooking where it genuinely saves time.
5. Track actual spend and waste for the week without judgement.
6. Adjust next week's plan: repeat winners, drop wasteful dishes.

## Approvals

Approving the basket and substitutions, especially allergen-related ones. Nothing that sends, publishes, books, pays, deletes or shares
should happen outside the approval rule you set at the start.

## Failure handling

- **Key ingredient unavailable:** swap to the planned alternative, not a new recipe mid-shop.
- **Budget blown by offers:** offers only count if the item was already needed.
- **Waste stays high:** cook less, freeze portions, shorten the plan to five days.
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
