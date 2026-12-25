# Composite workflow: Contract register with renewal radar

> Unofficial community example. Exact availability of each capability varies
> by plan, region, connected accounts and permissions. Adapt the steps to
> your tools; keep the approval and verification points.

**Capabilities combined:** Documents + spreadsheets + scheduling + email

## Scenario

Contracts, renewals and notice periods must never surprise you again.

## Inputs to prepare

- The goal in one sentence, plus constraints: budget, deadline, audience
  and anything that must not happen.
- Access to the accounts or files involved, connected through official
  flows — never passwords or secret keys in chat.
- A decision rule for approvals: what may proceed automatically and what
  always waits for you.

## Steps

1. Collect contracts into one register: parties, value, start, end, notice period, owner.
2. Extract key obligations and dates, verified against the documents.
3. Set reminders before notice deadlines, with enough time to negotiate.
4. Draft renewal or termination letters for approval when dates approach.
5. Log outcomes and archive superseded versions.
6. Quarterly review: spend by vendor and contracts to renegotiate.

## Approvals

Approving any letter sent and any renewal or termination. Nothing that sends, publishes, books, pays, deletes or shares
should happen outside the approval rule you set at the start.

## Failure handling

- **Clause ambiguous:** flag for a lawyer, do not interpret definitively.
- **Missing signed copy:** record the gap and request it from the counterparty.
- **Auto-renewal already triggered:** note the new dates and diarise earlier next time.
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
