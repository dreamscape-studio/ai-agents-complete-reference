# Composite workflow: Backup check: prove restores work before you need them

> Unofficial community example. Exact availability of each capability varies
> by plan, region, connected accounts and permissions. Adapt the steps to
> your tools; keep the approval and verification points.

**Capabilities combined:** Cloud storage + documents + scheduling

## Scenario

Backups that have never been restored are a hope, not a plan.

## Inputs to prepare

- The goal in one sentence, plus constraints: budget, deadline, audience
  and anything that must not happen.
- Access to the accounts or files involved, connected through official
  flows — never passwords or secret keys in chat.
- A decision rule for approvals: what may proceed automatically and what
  always waits for you.

## Steps

1. List what matters: documents, photos, projects, records, and where each lives.
2. Check each has at least two copies, one offsite or in cloud storage.
3. Restore a sample of each type to a test folder and open the files.
4. Fix gaps: missing folders, stale sync, expired storage.
5. Write a one-page recovery note: where things are, order to restore.
6. Schedule the next check and a reminder before storage renewals.

## Approvals

Approving storage purchases or deletions of old backups. Nothing that sends, publishes, books, pays, deletes or shares
should happen outside the approval rule you set at the start.

## Failure handling

- **Restore fails:** treat as urgent, make a fresh copy immediately.
- **Sync deleted files everywhere:** check version history and trash promptly.
- **Encryption key lost:** record the loss honestly and re-encrypt new backups with stored keys.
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
