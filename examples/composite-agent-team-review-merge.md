# Composite workflow: Run an agent team in lanes with independent review and one merge point

> Unofficial community example. Exact availability of each capability varies
> by plan, region, connected accounts and permissions. Adapt the steps to
> your tools; keep the approval and verification points.

**Capabilities combined:** Multi-agent delegation + code/files + review + integration

## Scenario

A project is too large for one pass, so work is split into independent lanes that must land as one coherent result.

## Inputs to prepare

- The goal in one sentence, plus constraints: budget, deadline, audience
  and anything that must not happen.
- Access to the accounts or files involved, connected through official
  flows — never passwords or secret keys in chat.
- A decision rule for approvals: what may proceed automatically and what
  always waits for you.

## Steps

1. Split the work into lanes with exclusive file or topic ownership and written deliverables.
2. Give each lane the same constraints: scope, quality bar, evidence required, what not to touch.
3. Collect deliveries with evidence (tests run, screenshots, sources), not just claims.
4. Assign a reviewer who did not do the work to check each delivery against the brief.
5. Fix or return failed items with specific, numbered findings.
6. Merge accepted work in one place, run the full check suite, and write a summary of what landed and what did not.

## Approvals

Approving the lane split and scope; approving the final merge and any publishing step. Nothing that sends, publishes, books, pays, deletes or shares
should happen outside the approval rule you set at the start.

## Failure handling

- **Two lanes edit the same file:** stop, pick one owner, re-apply the other change deliberately.
- **Delivery without evidence:** return it, do not merge on trust.
- **Reviewer rubber-stamps:** require findings or explicit checks performed.
- **Integration breaks tests:** revert the smallest suspect change and re-review.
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
