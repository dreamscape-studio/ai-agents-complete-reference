# Composite workflow: Plan a trip across flights, hotel, calendar and budget

> Unofficial community example. Exact availability of each capability varies
> by plan, region, connected accounts and permissions. Adapt the steps to
> your tools; keep the approval and verification points.

**Capabilities combined:** Flight search + hotel search + calendar + documents

## Scenario

A trip needs transport, lodging and time off to line up, within a total budget.

## Inputs to prepare

- The goal in one sentence, plus constraints: budget, deadline, audience
  and anything that must not happen.
- Access to the accounts or files involved, connected through official
  flows — never passwords or secret keys in chat.
- A decision rule for approvals: what may proceed automatically and what
  always waits for you.

## Steps

1. Fix dates, travellers, budget ceiling and must-haves (bags, cancellation, location).
2. Compare flights on total cost, duration, layovers and arrival time together.
3. Compare stays on total stay price, cancellation terms and distance to your anchor point.
4. Check the combination against your calendar and any visa or document deadlines.
5. Present two or three complete options with totals, not isolated bargains.
6. After approval and booking, add calendar events, save confirmations, and set check-in reminders.

## Approvals

Approving the chosen option and each payment; confirming passenger names exactly as on ID. Nothing that sends, publishes, books, pays, deletes or shares
should happen outside the approval rule you set at the start.

## Failure handling

- **Fare sells out during decision:** re-price the whole option, not just the flight.
- **Hotel total jumps with fees:** compare totals again before paying.
- **Schedule change by airline:** recheck hotel and transfers against new times.
- **Document deadline missed:** escalate immediately with official guidance links.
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
