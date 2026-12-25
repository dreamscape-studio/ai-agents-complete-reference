# Leaver Bot handover journey — Grok Bot

[Grok Bot reference](../README.md) | [user journeys index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

A leaver hands over Bots, files, and routines; access is revoked and verified.

## Inputs

- Bot list
- successor
- file inventory

## Steps

1. Name the person, their starting point, and the outcome they would call success.
2. Walk the journey step by step, marking where the named Bot acts, where the human decides, and where it waits.
3. Note every handoff and what context must survive it for the handover journey map to stay correct.
4. Identify the moment of highest risk (send, share, spend, delete) and put the gate there.
5. End with the artefact the person keeps and how they would undo or exit.

## Journey map

| Stage | Person does | Agent does | Gate or risk |
|---|---|---|---|
| Trigger |  |  |  |
| Prepare |  |  | Scope and permissions |
| Delegate |  |  | Instruction quality |
| Decide |  |  | Approval gate |
| File and exit |  |  | Evidence and undo path |

## Approval gate

Review each connector or MCP server's scope before authorising, and record who approved it. Shared sign-ins mean one Bot's login is every Bot's login.

## Evidence of completion

- The handover journey map exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the handover journey map were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final handover journey map are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- MCP server trustworthiness depends on the operator; model selection per Bot task is NOT VERIFIED.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
