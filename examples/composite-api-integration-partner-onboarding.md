# Composite workflow: Onboard a partner API integration safely

> Unofficial community example. Exact availability of each capability varies
> by plan, region, connected accounts and permissions. Adapt the steps to
> your tools; keep the approval and verification points.

**Capabilities combined:** Documents + code + email + spreadsheet

## Scenario

Integrating a partner API needs credentials handled properly, sandbox testing, error behaviour and a support path before production traffic.

## Inputs to prepare

- Partner documentation, sandbox access and rate limits.
- Data exchanged, privacy basis and retention expectations.
- Go-live criteria, monitoring and rollback plan.
- Access to the accounts or files involved, connected through official
  flows — never passwords or secret keys in chat.
- A decision rule for approvals: what may proceed automatically and what
  always waits for you.

## Steps

1. Read the documentation and list endpoints, auth method and error codes.
2. Store credentials in a secrets manager, never in code, chat or tickets.
3. Build against the sandbox with contract tests for success and failure.
4. Test rate limits, retries with backoff and idempotency where supported.
5. Agree monitoring, alerting and support contacts with the partner.
6. Go live in stages, watching error rates against sandbox baselines.

## Approvals

Approving production credentials, data sharing and go-live. Nothing that sends, publishes, books, pays, deletes or shares
should happen outside the approval rule you set at the start.

## Failure handling

- **Sandbox behaves unlike production:** verify with the partner in writing before launch.
- **Credential leaks into a log:** rotate immediately and scrub logs.
- **Partner changes the API:** version-pin where possible and subscribe to changelogs.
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
