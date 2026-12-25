# Worked example: API batch summaries

> Unofficial community reference. Manus capabilities named here are documented claims checked 2026-12-25 (see [sources](../sources.md)); anything unconfirmed is marked NOT VERIFIED. Credit costs vary by task and no fixed per-task price is assumed.

## Scenario

Programmatic submission of document-summary tasks with idempotency keys and per-task credit accounting. The pattern to notice is the division of labour:
Manus does the long multi-step production in its cloud sandbox, while the human
owns scope, credit ceiling, approval gates and final verification.

## How it ran

1. Brief written with goal, exclusions, credit ceiling and evidence of done.
2. Work staged so each stage ended in an inspectable artefact.
3. Irreversible steps held at human gates; third-party content treated as data.
4. Deliverable reviewed against its spec, citations sampled, numbers recomputed.
5. Credits and review minutes logged against the finished artefact.

## Outcome

Summary set and cost ledger. Costs are recorded from the run
itself rather than estimated afterwards, and anything unconfirmed in the
output is marked NOT VERIFIED instead of being smoothed over.

## Check

A retried submission creates no duplicate task or charge; untested API behaviour stays NOT VERIFIED.

## Related

- [Manus overview](../README.md)
- [More in this category](README.md)
- [Safety and privacy](../safety-and-privacy.md)
