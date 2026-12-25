# Composite workflow: Test product pricing with clean experiment design

> Unofficial community example. Exact availability of each capability varies
> by plan, region, connected accounts and permissions. Adapt the steps to
> your tools; keep the approval and verification points.

**Capabilities combined:** Spreadsheet + analytics + documents + email

## Scenario

Pricing changes affect revenue, churn and trust; a designed test with guardrails beats changing prices and hoping.

## Inputs to prepare

- Current pricing, margins, conversion and churn baselines.
- Segments that may see different prices and fairness constraints.
- Test duration, sample size and decision rule agreed in advance.
- Access to the accounts or files involved, connected through official
  flows — never passwords or secret keys in chat.
- A decision rule for approvals: what may proceed automatically and what
  always waits for you.

## Steps

1. State the hypothesis and the metric that decides, before launching.
2. Check legal, tax and advertised-price obligations for each market.
3. Run the test on a defined segment with a holdout where feasible.
4. Monitor guardrails: refunds, complaints, support load, churn signals.
5. Analyse by segment, not just the average that hides harm.
6. Decide, document reasoning and communicate changes clearly to customers.

## Approvals

Approving price changes, customer communication and any grandfathering policy. Nothing that sends, publishes, books, pays, deletes or shares
should happen outside the approval rule you set at the start.

## Failure handling

- **Early results look dramatic:** wait for the agreed sample; noise is loudest first.
- **Existing customers feel penalised:** honour published terms and explain the change early.
- **Test contaminates segments:** restart cleanly rather than analysing muddy data.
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
