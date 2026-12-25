# Simular Sai — Before API Key Creation Sai

> Unofficial community reference, checked 2026-12-25. Not affiliated with Simular Sai or its maker; official sources win on conflict. Original writing under the repository MIT licence. Documented boundary: GUI computer-use on a dedicated Windows or Linux cloud computer or your own Mac/Windows device (BYOD); a task card approved before work starts; live VM View; approvals collected in the Sai Needs You queue and answerable by iMessage, SMS or Telegram; scheduled routines; reusable team-shareable Skills and one-click Tools under Abilities; a Library of uploads and outputs; and a developer surface of Sai API, Python/TypeScript SDKs and the @simular-ai/sai-mcp MCP server. Anything unconfirmed is marked NOT VERIFIED.

## When to use it

Checks before creating a Sai API key for an integration.

## Inputs to provide

- integration purpose
- holder
- secret storage
- revocation steps

## Checklist

- [ ] Define purpose and holder
- [ ] Store key only in secret store
- [ ] Never place keys in prompts or Skills
- [ ] Test revocation on a spare key
- [ ] Confirm the approval gate held: nothing proceeded past sending, paying, publishing, deleting, signing in, or approving a task card that touches a real account without an explicit yes
- [ ] File the evidence outside Simular Sai: API key record

## Steps

1. Define purpose and holder.
2. Store key only in secret store.
3. Never place keys in prompts or Skills.
4. Test revocation on a spare key.

## Approval gate

Stop and get an explicit yes from the user before sending, paying, publishing, deleting, signing in, or approving a task card that touches a real account. A vague acknowledgement, an emoji, or silence in a busy thread is not approval for this item; the approval must name what is being approved and any ceiling that applies.

## Evidence of done

API key record. Check it against the source system, not only against Simular Sai's own summary, and keep a copy outside Simular Sai so an account or service change cannot erase the record.

## Limits and NOT VERIFIED

- Sai Unlimited ($500/month) is fair-use, one workspace, and heavy use may shift to an efficiency-optimized mode; fair-use thresholds are NOT VERIFIED.
- This page is a method, not a guarantee: vendor-documented capabilities are claims, and reliability for this exact use is NOT VERIFIED until you have run it on low-stakes cases and inspected the evidence.
- If any step requires a capability, integration, channel, or plan entitlement that is not visible in your own account, treat it as NOT VERIFIED and use the manual fallback in the steps instead of assuming it exists.

## Related

- [Checklists index](README.md) — all checklists items for Simular Sai
- [Simular Sai overview](../README.md)
- [Capabilities](../capabilities.md) · [Pricing and limits](../pricing-and-limits.md) · [Safety and privacy](../safety-and-privacy.md) · [Sources](../sources.md)

---

Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
