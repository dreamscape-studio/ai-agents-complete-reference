# Poke — Connected Accounts Scope Audit

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke or its maker; official sources win on conflict. Original writing under the repository MIT licence. Documented boundary: messaging-native use in familiar messaging apps; email and calendar management across Google and Microsoft accounts; reminders, proactive updates and Recipes; Poke Kitchen / MCP custom integrations; web search, tables/charts and PDF work per release notes; a claimable @poke.com address; and Poke Human errands on Ultra. Anything unconfirmed is marked NOT VERIFIED.

## When to use it

Audit every connected account's scope against what you actually use, and revoke the excess.

## Inputs to provide

- connection register
- provider settings pages
- last-used dates

## Steps

1. List each connection and its granted scope from the provider side.
2. Mark scopes never used in ninety days.
3. Revoke or narrow one connection at a time and test digests after each.
4. Update the register with dates.

## Approval gate

Stop and get an explicit yes from the user before sending a message in your name, spending credits or money, booking or cancelling, or widening a connected account's scope. A vague acknowledgement, an emoji, or silence in a busy thread is not approval for this item; the approval must name what is being approved and any ceiling that applies.

## Evidence of done

Scope table with revocations and test results. Check it against the source system, not only against Poke's own summary, and keep a copy outside Poke so an account or service change cannot erase the record.

## Limits and NOT VERIFIED

- Free and Pro allowances are not published as exact numeric quotas; after the allowance Poke continues in a lighter or slower mode (checked 2026-12-25).
- This page is a method, not a guarantee: vendor-documented capabilities are claims, and reliability for this exact use is NOT VERIFIED until you have run it on low-stakes cases and inspected the evidence.
- If any step requires a capability, integration, channel, or plan entitlement that is not visible in your own account, treat it as NOT VERIFIED and use the manual fallback in the steps instead of assuming it exists.

## Related

- [Security Audits index](README.md) — all security audits items for Poke
- [Poke overview](../README.md)
- [Capabilities](../capabilities.md) · [Pricing and limits](../pricing-and-limits.md) · [Safety and privacy](../safety-and-privacy.md) · [Sources](../sources.md)

---

Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
