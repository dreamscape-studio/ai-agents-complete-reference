# Composite workflow: Messy spreadsheet to cleaned data, analysis and report

> Unofficial community example. Exact availability of each capability varies
> by plan, region, connected accounts and permissions. Adapt the steps to
> your tools; keep the approval and verification points.

**Capabilities combined:** Spreadsheets + data analysis + documents + charts

## Scenario

A raw export must become a decision-ready summary without hiding data problems.

## Inputs to prepare

- The goal in one sentence, plus constraints: budget, deadline, audience
  and anything that must not happen.
- Access to the accounts or files involved, connected through official
  flows — never passwords or secret keys in chat.
- A decision rule for approvals: what may proceed automatically and what
  always waits for you.

## Steps

1. Copy the original file.
2. never clean the only copy.
3. Profile the data: rows, missing values, duplicates, odd types, date ranges.
4. Clean with a written log of every rule applied (trim, dedupe, standardise).
5. Analyse: totals, trends, segments, outliers, with definitions stated.
6. Write the report: answer first, evidence, caveats, what the data cannot say.
7. Add charts that match the cleaned numbers exactly.

## Approvals

Approving cleaning rules that delete or merge records; approving the report before sharing. Nothing that sends, publishes, books, pays, deletes or shares
should happen outside the approval rule you set at the start.

## Failure handling

- **Totals do not reconcile:** stop and find why before reporting.
- **Ambiguous categories:** ask, or group transparently and say so.
- **Outliers drive the story:** show results with and without them.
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
