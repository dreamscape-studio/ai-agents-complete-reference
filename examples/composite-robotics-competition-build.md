# Composite workflow: Build a competition robot as a team

> Unofficial community example. Exact availability of each capability varies
> by plan, region, connected accounts and permissions. Adapt the steps to
> your tools; keep the approval and verification points.

**Capabilities combined:** Calendar + documents + code + budget + video

## Scenario

A robotics competition mixes rules, strategy, mechanical build, code, driving practice and pit repairs under a fixed event date.

## Inputs to prepare

- Competition rules, game manual, event date and team roles.
- Budget, tools, parts inventory and workshop access.
- Mentor availability and safety requirements.
- Access to the accounts or files involved, connected through official
  flows — never passwords or secret keys in chat.
- A decision rule for approvals: what may proceed automatically and what
  always waits for you.

## Steps

1. Read the rules for constraints and scoring before designing anything.
2. Prototype mechanisms quickly and test against game pieces.
3. Build with weight and size budgets checked weekly, not at inspection.
4. Code autonomous and driver controls with versioned backups.
5. Practise driving and pit repairs under timed conditions.
6. Pack spares, tools and a match checklist; review after the event.

## Approvals

Approving purchases, travel arrangements and sharing team media. Nothing that sends, publishes, books, pays, deletes or shares
should happen outside the approval rule you set at the start.

## Failure handling

- **Robot is overweight:** cut by plan, not by drilling random holes at the event.
- **Mechanism fails in testing:** simplify to the reliable version; points beat elegance.
- **Code breaks before a match:** restore the last known-good version immediately.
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
