# Composite workflow: Audit personal data holdings and retention

> Unofficial community example. Exact availability of each capability varies
> by plan, region, connected accounts and permissions. Adapt the steps to
> your tools; keep the approval and verification points.

**Capabilities combined:** Documents + spreadsheet + email + calendar

## Scenario

A small organisation holds personal data in inboxes, drives and tools; it needs an honest register and deletion routine. This is organisation, not legal advice.

## Inputs to prepare

- List of systems holding personal data and who owns each.
- Retention rules you have adopted and any regulator guidance you follow.
- Data subject request process and response deadline you work to.
- Access to the accounts or files involved, connected through official
  flows — never passwords or secret keys in chat.
- A decision rule for approvals: what may proceed automatically and what
  always waits for you.

## Steps

1. Inventory each system: data types, purpose, owner and who can access it.
2. Flag data with no purpose, no owner or past its retention date.
3. Restrict access to the minimum per role and record changes.
4. Draft deletion and request-handling checklists with approval points.
5. Delete or archive approved items and log what was removed and when.
6. Schedule a quarterly review so the register stays true.

## Approvals

Approving deletions, access changes and any response to a data subject. Nothing that sends, publishes, books, pays, deletes or shares
should happen outside the approval rule you set at the start.

## Failure handling

- **Nobody knows why data is kept:** treat as a finding; decide purpose or delete with approval.
- **Deletion would break a legal hold:** stop and take qualified advice.
- **Access list includes leavers:** remove promptly and check shared links too.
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
