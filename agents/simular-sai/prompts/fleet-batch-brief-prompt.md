# Simular Sai — Fleet Batch Brief Prompt

> Unofficial community reference, checked 2026-12-25. Not affiliated with Simular Sai or its maker; official sources win on conflict. Original writing under the repository MIT licence. Documented boundary: GUI computer-use on a dedicated Windows or Linux cloud computer or your own Mac/Windows device (BYOD); a task card approved before work starts; live VM View; approvals collected in the Sai Needs You queue and answerable by iMessage, SMS or Telegram; scheduled routines; reusable team-shareable Skills and one-click Tools under Abilities; a Library of uploads and outputs; and a developer surface of Sai API, Python/TypeScript SDKs and the @simular-ai/sai-mcp MCP server. Anything unconfirmed is marked NOT VERIFIED.

## When to use it

Brief a batch split across named machines with per-machine scope.

## Inputs to provide

- batch items
- machine assignments
- approval rules
- evidence needs

## Copy-ready prompt

```text
Help me with: fleet batch brief prompt. Brief a batch split across named machines with per-machine scope
Inputs: batch items, machine assignments, approval rules, evidence needs.
Work in this order: (1) assign items to named machines explicitly. (2) state per-machine accounts and scope. (3) queue consequential steps for approval. (4) report per-machine completion with artifacts.
Stop and ask me before sending, paying, publishing, deleting, signing in, or approving a task card that touches a real account.
Report back with: fleet batch report. Mark anything you could not confirm NOT VERIFIED instead of guessing.
```

## Steps

1. Assign items to named machines explicitly.
2. State per-machine accounts and scope.
3. Queue consequential steps for approval.
4. Report per-machine completion with artifacts.

## Approval gate

Stop and get an explicit yes from the user before sending, paying, publishing, deleting, signing in, or approving a task card that touches a real account. A vague acknowledgement, an emoji, or silence in a busy thread is not approval for this item; the approval must name what is being approved and any ceiling that applies.

## Evidence of done

Fleet batch report. Check it against the source system, not only against Simular Sai's own summary, and keep a copy outside Simular Sai so an account or service change cannot erase the record.

## Limits and NOT VERIFIED

- Vendor-reported OSWorld 2.1 binary completion is about 41.7% (partial score 77.3% single run): long tasks still often need human rescue. These are vendor-reported figures, not independent proof.
- This page is a method, not a guarantee: vendor-documented capabilities are claims, and reliability for this exact use is NOT VERIFIED until you have run it on low-stakes cases and inspected the evidence.
- If any step requires a capability, integration, channel, or plan entitlement that is not visible in your own account, treat it as NOT VERIFIED and use the manual fallback in the steps instead of assuming it exists.

## Related

- [Prompts index](README.md) — all prompts items for Simular Sai
- [Simular Sai overview](../README.md)
- [Capabilities](../capabilities.md) · [Pricing and limits](../pricing-and-limits.md) · [Safety and privacy](../safety-and-privacy.md) · [Sources](../sources.md)

---

Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
