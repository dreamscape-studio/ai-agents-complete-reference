# Composite workflow: Cut an open-source release with changelog and community notes

> Unofficial community example. Exact availability of each capability varies
> by plan, region, connected accounts and permissions. Adapt the steps to
> your tools; keep the approval and verification points.

**Capabilities combined:** Code + documents + email + calendar

## Scenario

Maintainers must turn merged work into a trustworthy release: versioning, changelog, security notes, artefacts and thanks.

## Inputs to prepare

- Versioning policy, supported versions and release cadence.
- Merged changes, breaking changes and security fixes included.
- Build, signing and publishing pipeline and who holds access.
- Access to the accounts or files involved, connected through official
  flows — never passwords or secret keys in chat.
- A decision rule for approvals: what may proceed automatically and what
  always waits for you.

## Steps

1. Freeze scope and list every change since the last release from the tracker.
2. Write the changelog for users: features, fixes, breaking changes, migration steps.
3. Run the full test suite and build artefacts from a clean checkout.
4. Draft release notes crediting contributors accurately.
5. Publish, verify downloads and checksums from a fresh machine.
6. Monitor issues for regressions and prepare a patch path.

## Approvals

Approving the version number, release notes and publishing artefacts. Nothing that sends, publishes, books, pays, deletes or shares
should happen outside the approval rule you set at the start.

## Failure handling

- **Breaking change slipped in:** call it out prominently or bump the major version.
- **Artefact differs from source:** rebuild from the tag and investigate before announcing.
- **Security fix included:** coordinate disclosure timing with reporters.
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
