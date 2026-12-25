# Composite workflow: Prepare a car for a road trip and keep maintenance on schedule

> Unofficial community example. Exact availability of each capability varies
> by plan, region, connected accounts and permissions. Adapt the steps to
> your tools; keep the approval and verification points.

**Capabilities combined:** Documents + calendar + maps + shopping + budget

## Scenario

A long drive is coming and service history, tyre condition, documents and route stops need checking together, not the night before departure.

## Inputs to prepare

- Vehicle details, last service date and mileage, and any warning lights or noises.
- Trip dates, route, passengers and luggage constraints.
- Insurance, registration and breakdown-cover documents and expiry dates.
- Access to the accounts or files involved, connected through official
  flows — never passwords or secret keys in chat.
- A decision rule for approvals: what may proceed automatically and what
  always waits for you.

## Steps

1. Summarise service history and list items due by date or mileage before the trip.
2. Check document expiry against the whole trip, including return date.
3. Plan route legs with fuel or charging, rest stops and overnight points from live map data.
4. Price needed parts, tyres or servicing with fitting included, not part price alone.
5. Book the service or inspection only after approval, then add it to the calendar.
6. After the trip, log mileage, fuel and any faults for the next maintenance cycle.

## Approvals

Approving bookings and purchases, and confirming registration and plate details character by character. Nothing that sends, publishes, books, pays, deletes or shares
should happen outside the approval rule you set at the start.

## Failure handling

- **A safety item is overdue:** do not plan around it; schedule repair before departure.
- **Route data is stale:** recheck roadworks and closures on departure morning.
- **Quote excludes labour:** request the all-in total before comparing.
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
