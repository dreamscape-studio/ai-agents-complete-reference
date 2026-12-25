# Composite workflow: Home office backup: the 3-2-1 system tested, not assumed

> Unofficial community example. Exact availability of each capability varies
> by plan, region, connected accounts and permissions. Adapt the steps to
> your tools; keep the approval and verification points.

**Capabilities combined:** Files + cloud storage + calendar

## Scenario

Backups that have never been restored are a hope, not a system.

## Inputs to prepare

- The goal in one sentence, plus constraints: budget, deadline, audience
  and anything that must not happen.
- Access to the accounts or files involved, connected through official
  flows — never passwords or secret keys in chat.
- A decision rule for approvals: what may proceed automatically and what
  always waits for you.

## Steps

1. Inventory critical files: documents, photos, accounts, project data.
2. Set three copies, two media, one off-site or cloud, encrypted.
3. Automate schedules and alert on failure, not just success.
4. Test restore of real files quarterly and time it.
5. Document passwords recovery and who can access what in emergency.
6. Review storage costs and delete true duplicates safely.

## Approvals

Approving cloud plans and any deletions. Nothing that sends, publishes, books, pays, deletes or shares
should happen outside the approval rule you set at the start.

## Failure handling

- **Backup silently failing:** alerts plus quarterly restore tests catch it.
- **Ransomware:** disconnect, preserve evidence, restore from clean copy.
- **Lost laptop:** revoke sessions, restore to replacement, review encryption.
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
