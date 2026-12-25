# Desktop permission test — Manus evaluation

> Unofficial community reference, checked 2026-12-25. Not affiliated with Manus or its maker. Original writing under the repository MIT licence. Vendor claims are documented claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. See [capabilities](../capabilities.md), [pricing and limits](../pricing-and-limits.md) and [sources](../sources.md).

## When to use

Use this when testing Manus Studio permission modes against folder boundaries. It is grounded in Manus's documented surfaces: Wide Research, long multi-step cloud-sandbox tasks, web/mobile/game builds, slides and media, data analysis, cloud browser and Browser Operator, automations, Mail Manus, connectors, Manus Studio and the API. If your case needs a surface beyond those, treat that part as NOT VERIFIED and test it on a low-stakes task first.

## Inputs

- Pass criteria written before testing testing Manus Studio permission modes against folder boundaries
- Routine, edge and adversarial test cases with known expected results
- A fixed recording format: inputs, outputs, time, cost, approval prompts
- The source evidence each output will be checked against
- Where raw outputs and the permission test record will be kept

## Steps

1. Write the pass criteria for testing Manus Studio permission modes against folder boundaries before testing, including what counts as a failure even if the output looks polished.
2. Build a small test set mixing a routine case, an edge case, and a case designed to tempt the known risk: granting broad local access.
3. Run each case the same way, recording inputs, outputs, time, cost and every approval prompt shown.
4. Score against the criteria without editing them afterwards; note disagreements between the summary and the source evidence.
5. Keep the permission test record with raw outputs so the evaluation can be repeated after any plan, model or settings change.

## Approval gate

Stop and get an explicit yes before granting broad local access. The approval request must show the exact action, recipient or merchant, full total or scope, timing, and cancellation or undo terms — never a vague summary. A first-time recipient, merchant, account or data class keeps its gate even if similar tasks were approved before.

## Evidence of done

Done means the permission test record exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Manus's summary alone. Log cost or credit use and review minutes beside it.

## Limits and NOT VERIFIED

- There is no fixed published per-task credit price, the upper credit-tier ladder is NOT VERIFIED, and continuity after the 2026 ownership disruption must not be assumed.
- Whether Manus supports every detail of this exact case is NOT VERIFIED; confirm on official pages or with a low-stakes test before relying on it for money, deadlines or other people's data.
- The specific risk to design against here is granting broad local access; if it happens, stop, preserve evidence, undo harm directly with the source, and change the standing rule before retrying.

## Related

- [All Manus evaluations](README.md)
- [Manus overview](../README.md)
- [Safety and privacy](../safety-and-privacy.md)
