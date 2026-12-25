# Poke — Inbox by Decision Type

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke or its maker; official sources win on conflict. Original writing under the repository MIT licence. Documented boundary: messaging-native use in familiar messaging apps; email and calendar management across Google and Microsoft accounts; reminders, proactive updates and Recipes; Poke Kitchen / MCP custom integrations; web search, tables/charts and PDF work per release notes; a claimable @poke.com address; and Poke Human errands on Ultra. Anything unconfirmed is marked NOT VERIFIED.

## When to use it

Sort today's inbox by decision type instead of sender.

## Inputs to provide

- decision types
- maximum items
- digest time

## Copy-ready prompt

```text
Help me with: inbox by decision type. Sort today's inbox by decision type instead of sender
Inputs: decision types, maximum items, digest time.
Work in this order: (1) classify mail needing my decision by type. (2) list amount or deadline per item. (3) separate information-only mail into one line. (4) cap the list and name what was cut.
Stop and ask me before sending a message in your name, spending credits or money, booking or cancelling, or widening a connected account's scope.
Report back with: decision-typed inbox list. Mark anything you could not confirm NOT VERIFIED instead of guessing.
```

## Steps

1. Classify mail needing my decision by type.
2. List amount or deadline per item.
3. Separate information-only mail into one line.
4. Cap the list and name what was cut.

## Approval gate

Stop and get an explicit yes from the user before sending a message in your name, spending credits or money, booking or cancelling, or widening a connected account's scope. A vague acknowledgement, an emoji, or silence in a busy thread is not approval for this item; the approval must name what is being approved and any ceiling that applies.

## Evidence of done

Decision-typed inbox list. Check it against the source system, not only against Poke's own summary, and keep a copy outside Poke so an account or service change cannot erase the record.

## Limits and NOT VERIFIED

- Ultra is $199/month in the dated snapshot and human-task expenses and top-ups can add cost beyond the plan price; annual prices were NOT VERIFIED on the official pricing page checked.
- This page is a method, not a guarantee: vendor-documented capabilities are claims, and reliability for this exact use is NOT VERIFIED until you have run it on low-stakes cases and inspected the evidence.
- If any step requires a capability, integration, channel, or plan entitlement that is not visible in your own account, treat it as NOT VERIFIED and use the manual fallback in the steps instead of assuming it exists.

## Related

- [Prompts index](README.md) — all prompts items for Poke
- [Poke overview](../README.md)
- [Capabilities](../capabilities.md) · [Pricing and limits](../pricing-and-limits.md) · [Safety and privacy](../safety-and-privacy.md) · [Sources](../sources.md)

---

Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
