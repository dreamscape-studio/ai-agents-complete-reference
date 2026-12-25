# Meeting decision extractor prompt — Genspark

[Genspark reference](../README.md) | [prompts index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Verify credits, plan benefits, model availability, and commercial-use terms in-product before relying on any step. Team pricing conflicted across official pages and is NOT VERIFIED here.

## When to use

Ask to extract decisions, owners, and dates from a meeting transcript only.

## Copy-ready prompt

> Ask to extract decisions, owners, and dates from a meeting transcript only.

## Inputs

- transcript
- attendee list

## Steps

1. Replace every bracketed field; a prompt sent with placeholders teaches the agent to guess.
2. Send it in Super Agent or the named Genspark tool and read the whole answer before acting on any part of it.
3. Open the cited sources for dates, amounts, and names in the decision extract.
4. If the answer is thin, narrow the scope or date window rather than repeating it louder.
5. Save the version that worked, with its date, where you will find it next time.

## Approval gate

The workspace owner approves who receives the deliverable and whether they get an editable file, a view link, or an export. Check GenTeam membership before sharing client work.

## Evidence of completion

- The decision extract exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the decision extract were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final decision extract are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- GenTeam permission granularity per artefact is NOT VERIFIED here; test with a non-sensitive deliverable first.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
