# Composite workflow: Run a mobile app beta and triage feedback

> Unofficial community example. Exact availability of each capability varies
> by plan, region, connected accounts and permissions. Adapt the steps to
> your tools; keep the approval and verification points.

**Capabilities combined:** App builds + email + spreadsheet + issue tracker

## Scenario

A beta group reports bugs, confusion and wishes in every channel; the team needs one triaged list tied to build numbers.

## Inputs to prepare

- Beta build number, supported devices and known issues.
- Tester list, consent for diagnostics and feedback channels.
- Release criteria: what must be true before public launch.
- Access to the accounts or files involved, connected through official
  flows — never passwords or secret keys in chat.
- A decision rule for approvals: what may proceed automatically and what
  always waits for you.

## Steps

1. Publish tester instructions: what to test, how to report, what not to share.
2. Collect every report into one log with build, device and steps.
3. Reproduce or mark precisely what is missing; deduplicate by root cause.
4. Prioritise crashes and data loss above polish, with reasons recorded.
5. Ship fixes in numbered builds with notes testers can verify.
6. Close the beta against the release criteria, listing accepted known issues.

## Approvals

Approving builds sent to testers, replies and the go or no-go decision. Nothing that sends, publishes, books, pays, deletes or shares
should happen outside the approval rule you set at the start.

## Failure handling

- **Crash only on one device:** keep it open with device details, do not close as unreproducible.
- **Tester shares unreleased screens:** remind of the agreement privately and review tester access.
- **Feedback volume overwhelms:** triage daily in short batches; silence reads as abandonment.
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
