# Composite workflow: Compare products, buy with approval, and track delivery

> Unofficial community example. Exact availability of each capability varies
> by plan, region, connected accounts and permissions. Adapt the steps to
> your tools; keep the approval and verification points.

**Capabilities combined:** Shopping search + wallet checkout + package tracking + reminders

## Scenario

You need a specific item, want the best total price from a trustworthy seller, and want delivery followed up.

## Inputs to prepare

- The goal in one sentence, plus constraints: budget, deadline, audience
  and anything that must not happen.
- Access to the accounts or files involved, connected through official
  flows — never passwords or secret keys in chat.
- A decision rule for approvals: what may proceed automatically and what
  always waits for you.

## Steps

1. State must-haves, budget including delivery, and deal-breakers (returns, warranty, seller rating).
2. Compare a shortlist on total delivered price, not headline price.
3. Verify the chosen listing live: stock, seller, delivery estimate, return terms.
4. Present the exact cart and total for approval before any payment.
5. After purchase, save the order confirmation and tracking number to your records.
6. Schedule tracking checks and alert only on delay, failed delivery or arrival.

## Approvals

Approving the shortlist choice and, separately, the final payment with its exact total. Nothing that sends, publishes, books, pays, deletes or shares
should happen outside the approval rule you set at the start.

## Failure handling

- **Price or stock changes at checkout:** stop and re-present, never substitute silently.
- **Payment declined:** report the reason given and ask how to proceed, do not retry blindly.
- **Tracking stalls:** contact the seller with order details after a defined wait.
- **Wrong item arrives:** start the return within the window using the saved confirmation.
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
