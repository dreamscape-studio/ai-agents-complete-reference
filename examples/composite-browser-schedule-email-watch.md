# Composite workflow: Watch a web page, schedule checks, and email only real changes

> Unofficial community example. Exact availability of each capability varies
> by plan, region, connected accounts and permissions. Adapt the steps to
> your tools; keep the approval and verification points.

**Capabilities combined:** Browser research + scheduling + email

## Scenario

A price, deadline or availability page changes rarely, and you want to know promptly without refreshing it yourself.

## Inputs to prepare

- The goal in one sentence, plus constraints: budget, deadline, audience
  and anything that must not happen.
- Access to the accounts or files involved, connected through official
  flows — never passwords or secret keys in chat.
- A decision rule for approvals: what may proceed automatically and what
  always waits for you.

## Steps

1. Define exactly what counts as a change (price below X, new date, sold out) and what is noise.
2. Capture a dated baseline snapshot of the page with the key fields extracted.
3. Create a scheduled check at a polite interval matched to how fast the page can change.
4. On each check, compare against the baseline and ignore layout-only differences.
5. When a real change is found, draft an email with old value, new value, time and source link.
6. Send only under your approval rule, then update the baseline and log the change.

## Approvals

Approving the watch definition, check interval, and whether alert emails may send automatically or need a tap each time. Nothing that sends, publishes, books, pays, deletes or shares
should happen outside the approval rule you set at the start.

## Failure handling

- **Page layout changes break extraction:** fall back to full-text diff and flag for review.
- **Site blocks automated checks:** slow the interval, use official alerts or RSS if offered.
- **False alerts:** tighten the change definition and require two consecutive sightings.
- **Missed change between checks:** shorten interval only if the source tolerates it.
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
