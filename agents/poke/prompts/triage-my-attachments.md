# Poke — Triage My Attachments

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke or its maker; official sources win on conflict. Original writing under the repository MIT licence. Documented boundary: messaging-native use in familiar messaging apps; email and calendar management across Google and Microsoft accounts; reminders, proactive updates and Recipes; Poke Kitchen / MCP custom integrations; web search, tables/charts and PDF work per release notes; a claimable @poke.com address; and Poke Human errands on Ultra. Anything unconfirmed is marked NOT VERIFIED.

## When to use it

Triage this week's attachments by deadline and required action.

## Inputs to provide

- attachment window
- action types
- output format

## Copy-ready prompt

```text
Help me with: triage my attachments. Triage this week's attachments by deadline and required action
Inputs: attachment window, action types, output format.
Work in this order: (1) list attachments with sender, deadline and action. (2) rank by deadline. (3) flag anything requiring signature or payment. (4) quote deadline source lines.
Stop and ask me before sending a message in your name, spending credits or money, booking or cancelling, or widening a connected account's scope.
Report back with: ranked attachment triage. Mark anything you could not confirm NOT VERIFIED instead of guessing.
```

## Steps

1. List attachments with sender, deadline and action.
2. Rank by deadline.
3. Flag anything requiring signature or payment.
4. Quote deadline source lines.

## Approval gate

Stop and get an explicit yes from the user before sending a message in your name, spending credits or money, booking or cancelling, or widening a connected account's scope. A vague acknowledgement, an emoji, or silence in a busy thread is not approval for this item; the approval must name what is being approved and any ceiling that applies.

## Evidence of done

Ranked attachment triage. Check it against the source system, not only against Poke's own summary, and keep a copy outside Poke so an account or service change cannot erase the record.

## Limits and NOT VERIFIED

- Whether a named third-party integration is available in your account, and its exact permission scopes, is NOT VERIFIED unless shown in your own Poke settings.
- This page is a method, not a guarantee: vendor-documented capabilities are claims, and reliability for this exact use is NOT VERIFIED until you have run it on low-stakes cases and inspected the evidence.
- If any step requires a capability, integration, channel, or plan entitlement that is not visible in your own account, treat it as NOT VERIFIED and use the manual fallback in the steps instead of assuming it exists.

## Related

- [Prompts index](README.md) — all prompts items for Poke
- [Poke overview](../README.md)
- [Capabilities](../capabilities.md) · [Pricing and limits](../pricing-and-limits.md) · [Safety and privacy](../safety-and-privacy.md) · [Sources](../sources.md)

---

Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
