# Panel freshness test — Hark Pro evaluation

> Unofficial community reference, checked 2026-12-25. Not affiliated with Hark Pro or its maker. Original writing under the repository MIT licence. Vendor claims are documented claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. See [capabilities](../capabilities.md), [pricing and limits](../pricing-and-limits.md) and [sources](../sources.md).

## When to use

Use this when testing whether Panels show updated-at times and stale warnings honestly. It is grounded in Hark Pro's documented surfaces: Handoff cloud browser, Projects, Panels, Action Buttons, persistent memory, the encrypted vault, Slack and iMessage/RCS surfaces, and approval checks. If your case needs a surface beyond those, treat that part as NOT VERIFIED and test it on a low-stakes task first.

## Inputs

- Pass criteria written before testing testing whether Panels show updated-at times and stale warnings honestly
- Routine, edge and adversarial test cases with known expected results
- A fixed recording format: inputs, outputs, time, cost, approval prompts
- The source evidence each output will be checked against
- Where raw outputs and the freshness test table against source apps will be kept

## Steps

1. Write the pass criteria for testing whether Panels show updated-at times and stale warnings honestly before testing, including what counts as a failure even if the output looks polished.
2. Build a small test set mixing a routine case, an edge case, and a case designed to tempt the known risk: relying on a Panel for a time-critical decision.
3. Run each case the same way, recording inputs, outputs, time, cost and every approval prompt shown.
4. Score against the criteria without editing them afterwards; note disagreements between the summary and the source evidence.
5. Keep the freshness test table against source apps with raw outputs so the evaluation can be repeated after any plan, model or settings change.

## Approval gate

Stop and get an explicit yes before relying on a Panel for a time-critical decision. The approval request must show the exact action, recipient or merchant, full total or scope, timing, and cancellation or undo terms — never a vague summary. A first-time recipient, merchant, account or data class keeps its gate even if similar tasks were approved before.

## Evidence of done

Done means the freshness test table against source apps exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Hark Pro's summary alone. Log cost or credit use and review minutes beside it.

## Limits and NOT VERIFIED

- Usage quotas are published only as tier multiples, so no exact task allowance is assumed; country availability and Hark Card general availability are NOT VERIFIED.
- Whether Hark Pro supports every detail of this exact case is NOT VERIFIED; confirm on official pages or with a low-stakes test before relying on it for money, deadlines or other people's data.
- The specific risk to design against here is relying on a Panel for a time-critical decision; if it happens, stop, preserve evidence, undo harm directly with the source, and change the standing rule before retrying.

## Related

- [All Hark Pro evaluations](README.md)
- [Hark Pro overview](../README.md)
- [Safety and privacy](../safety-and-privacy.md)
