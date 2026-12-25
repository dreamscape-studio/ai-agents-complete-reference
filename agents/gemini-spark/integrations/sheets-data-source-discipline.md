# Sheets data source discipline — Gemini Spark

[Gemini Spark reference](../README.md) | [integrations index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Keep one master Sheet per tracker and let Task append rows only through a reviewed staging tab.

## Inputs

- master sheets
- staging tabs

## Steps

1. Decide the system of record first: when the two sides disagree, which one wins for the Sheets staging configuration?
2. Authorise the connection as the named owner, not a shared or borrowed account.
3. Seed it with a small, checkable subset before opening the full history.
4. Watch the first week for duplicates, missing fields, and timezone drift in the Sheets staging configuration.
5. Document the failure behaviour: what queues, what retries, and what a human must redo.

## Integration record

| Field | Entry |
|---|---|
| Systems connected |  |
| Data crossing, each direction |  |
| Scope granted | Read / write, exact objects |
| System of record |  |
| Owner and review date |  |
| Revocation path, tested |  |

## Approval gate

Approve exactly which files, photos, or account data leave Google services. Safety checks pause before sharing health, financial, or government-ID information; treat that pause as a stop, not a formality.

## Evidence of completion

- The Sheets staging configuration exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the Sheets staging configuration were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final Sheets staging configuration are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Personal Google Account only for tasks; work and school accounts are not supported for now, and EEA, Nigeria, Switzerland, and the UK are excluded per the help page.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
