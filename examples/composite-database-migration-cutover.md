# Composite workflow: Migrate a database with rehearsal and rollback

> Unofficial community example. Exact availability of each capability varies
> by plan, region, connected accounts and permissions. Adapt the steps to
> your tools; keep the approval and verification points.

**Capabilities combined:** Code + documents + calendar + monitoring

## Scenario

A database migration risks downtime and silent data loss; rehearsal, verification counts and a rollback decision point make it boring, which is the goal.

## Inputs to prepare

- Source and target systems, data volumes and downtime window.
- Schema changes, transformation rules and data owners.
- Backup status and restore time actually tested.
- Access to the accounts or files involved, connected through official
  flows — never passwords or secret keys in chat.
- A decision rule for approvals: what may proceed automatically and what
  always waits for you.

## Steps

1. Profile the data: row counts, sizes, encodings and problem values.
2. Write the migration as repeatable scripts, not manual steps.
3. Rehearse on a copy, timing every stage and verifying counts and checksums.
4. Freeze writes or plan dual-write for the cutover window.
5. Cut over with a go or no-go checkpoint and a named decision maker.
6. Verify application behaviour, then keep the old system read-only for an agreed period.

## Approvals

Approving the cutover window, go or no-go call and eventual decommissioning. Nothing that sends, publishes, books, pays, deletes or shares
should happen outside the approval rule you set at the start.

## Failure handling

- **Rehearsal overruns the window:** optimise or split the migration; do not hope.
- **Counts mismatch:** stop and reconcile before users write new data.
- **Rollback is needed:** execute the rehearsed plan, then diagnose offline.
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
