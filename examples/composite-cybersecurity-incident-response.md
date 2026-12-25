# Composite workflow: Respond to a suspected account or device compromise

> Unofficial community example. Exact availability of each capability varies
> by plan, region, connected accounts and permissions. Adapt the steps to
> your tools; keep the approval and verification points.

**Capabilities combined:** Email + documents + calendar + security checklist

## Scenario

A suspected compromise needs calm containment: secure accounts from a clean device, preserve evidence and communicate without spreading panic. Defensive steps only.

## Inputs to prepare

- Which accounts or devices are affected and what was observed, with times.
- Recovery options: backup codes, trusted devices, provider support routes.
- Who must be notified: employer, bank, contacts, regulator if applicable.
- Access to the accounts or files involved, connected through official
  flows — never passwords or secret keys in chat.
- A decision rule for approvals: what may proceed automatically and what
  always waits for you.

## Steps

1. From a clean device, change passwords and revoke sessions on critical accounts first.
2. Enable strong two-factor authentication and check recovery addresses and forwarding rules.
3. Preserve evidence: screenshots, headers, timestamps, before deleting anything.
4. Check bank and payment accounts for unauthorised activity and alert providers.
5. Notify affected contacts with facts and what to watch for.
6. Write a timeline and lessons: entry point, gaps closed, monitoring set.

## Approvals

Approving notifications and any provider or bank communication; law-enforcement or regulator steps follow official guidance. Nothing that sends, publishes, books, pays, deletes or shares
should happen outside the approval rule you set at the start.

## Failure handling

- **Locked out of the main account:** use provider recovery flows only, never paid unlock services.
- **Money has moved:** call the bank immediately using the number on the card.
- **Cause is unclear:** keep monitoring and restrictions until a cause is found or ruled out.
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
