# Third-party app connection audit — Gemini Spark

[Gemini Spark reference](../README.md) | [integrations index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Audit connected apps such as Canva, Instacart, OpenTable, or Dropbox for scope, region availability, and last use.

## Inputs

- connected app list
- usage history

## Steps

1. Write the data-minimisation rule before connecting: fields needed for the connected app audit report, nothing else.
2. Connect in a test or low-sensitivity account first where the product allows it.
3. Verify the connected app audit report end to end, including who can see it on the receiving side.
4. Set an owner and a review date in your integration register.
5. Plan the exit now: export format, deletion, and what breaks when it is switched off.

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

Connect apps narrowly, one at a time, and review what each connected app or custom MCP server can read and write. Disconnect anything unused; audit monthly.

## Evidence of completion

- The connected app audit report exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the connected app audit report were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final connected app audit report are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Custom MCP server behaviour depends on the server operator; Google-side sandboxing does not make a third-party server trustworthy.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
