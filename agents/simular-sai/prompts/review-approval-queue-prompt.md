# Simular Sai — Review Approval Queue Prompt

> Unofficial community reference, checked 2026-12-25. Not affiliated with Simular Sai or its maker; official sources win on conflict. Original writing under the repository MIT licence. Documented boundary: GUI computer-use on a dedicated Windows or Linux cloud computer or your own Mac/Windows device (BYOD); a task card approved before work starts; live VM View; approvals collected in the Sai Needs You queue and answerable by iMessage, SMS or Telegram; scheduled routines; reusable team-shareable Skills and one-click Tools under Abilities; a Library of uploads and outputs; and a developer surface of Sai API, Python/TypeScript SDKs and the @simular-ai/sai-mcp MCP server. Anything unconfirmed is marked NOT VERIFIED.

## When to use it

Summarise the approval queue by risk, amount, and age before deciding.

## Inputs to provide

- queue access
- risk categories
- summary format

## Copy-ready prompt

```text
Help me with: review approval queue prompt. Summarise the approval queue by risk, amount, and age before deciding
Inputs: queue access, risk categories, summary format.
Work in this order: (1) group pending approvals by type and amount. (2) flag oldest and riskiest first. (3) state what each approval authorises. (4) decide nothing for me.
Stop and ask me before sending, paying, publishing, deleting, signing in, or approving a task card that touches a real account.
Report back with: queue summary. Mark anything you could not confirm NOT VERIFIED instead of guessing.
```

## Steps

1. Group pending approvals by type and amount.
2. Flag oldest and riskiest first.
3. State what each approval authorises.
4. Decide nothing for me.

## Approval gate

Stop and get an explicit yes from the user before sending, paying, publishing, deleting, signing in, or approving a task card that touches a real account. A vague acknowledgement, an emoji, or silence in a busy thread is not approval for this item; the approval must name what is being approved and any ceiling that applies.

## Evidence of done

Queue summary. Check it against the source system, not only against Simular Sai's own summary, and keep a copy outside Simular Sai so an account or service change cannot erase the record.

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
