# Research topic monitoring digest — Genspark

[Genspark reference](../README.md) | [automations index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Verify credits, plan benefits, model availability, and commercial-use terms in-product before relying on any step. Team pricing conflicted across official pages and is NOT VERIFIED here.

## When to use

Monitor a research topic and digest new sources with relevance notes weekly.

## Inputs

- topic definition
- source rules

## Steps

1. Write the automation as a contract: if this trigger, then this topic monitoring digest, never these actions.
2. Test the edge cases first: empty input, duplicate trigger, holiday, and time-zone change.
3. Keep approvals on for any external or irreversible step, however routine it feels.
4. Log each run with inputs, output link, and corrections so drift is visible.
5. Set an expiry or review date; automations outlive the need that created them.

## Automation contract

| Field | Entry |
|---|---|
| Trigger or schedule |  |
| Inputs and scope |  |
| Artefact each run |  |
| Never do |  |
| Failure alert goes to |  |
| Pause method and owner |  |
| Review or expiry date |  |

## Approval gate

Read-only research still burns credits on some models; set the source window and require citations, then open the sources before acting.

## Evidence of completion

- The topic monitoring digest exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the topic monitoring digest were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final topic monitoring digest are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Deep Research and Fact Check output is only as good as its sources; a citation that does not support the claim is a failed check, not a pass.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
