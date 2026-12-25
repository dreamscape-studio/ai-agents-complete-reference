# Composite workflow: Dental practice recall and failed-appointment system

> Unofficial community example. Exact availability of each capability varies
> by plan, region, connected accounts and permissions. Adapt the steps to
> your tools; keep the approval and verification points.

**Capabilities combined:** Calendar + email + spreadsheets

## Scenario

Recalls based on risk, not habit, keep chairs full and patients healthier.

## Inputs to prepare

- The goal in one sentence, plus constraints: budget, deadline, audience
  and anything that must not happen.
- Access to the accounts or files involved, connected through official
  flows — never passwords or secret keys in chat.
- A decision rule for approvals: what may proceed automatically and what
  always waits for you.

## Steps

1. Segment patients by recall interval set by the clinician.
2. Send staged reminders by text, email, and letter for non-responders.
3. Fill cancellations from a short-notice list matched by treatment length.
4. Track failed appointments and apply the policy fairly with warnings.
5. Audit recall coverage and overdue high-risk patients monthly.
6. Review reminder wording for clarity, cost, and accessibility.

## Approvals

Approving patient communications and policy enforcement. Nothing that sends, publishes, books, pays, deletes or shares
should happen outside the approval rule you set at the start.

## Failure handling

- **Contact details stale:** verify at every visit and bounce-back review.
- **Chair time wasted:** overbook only where evidence supports it.
- **Complaint about charges:** show the agreed policy and appointment record.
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
