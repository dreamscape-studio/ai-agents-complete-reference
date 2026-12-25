# Poke — Integration Test Record

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke or its maker; official sources win on conflict. Original writing under the repository MIT licence. Documented boundary: messaging-native use in familiar messaging apps; email and calendar management across Google and Microsoft accounts; reminders, proactive updates and Recipes; Poke Kitchen / MCP custom integrations; web search, tables/charts and PDF work per release notes; a claimable @poke.com address; and Poke Human errands on Ultra. Anything unconfirmed is marked NOT VERIFIED.

## When to use it

Record harmless test results for a new integration before real use.

## Inputs to provide

- integration name
- test cases
- expected results
- actual results

## Fill-in template

```text
INTEGRATION TEST RECORD
integration name: [fill in]
test cases: [fill in]
expected results: [fill in]
actual results: [fill in]
Approval gate: ask me before sending a message in your name, spending credits or money, booking or cancelling, or widening a connected account's scope
Evidence I will check: test record with decision
Review date: [date]
```

## Steps

1. Define harmless tests before connecting.
2. Record actual versus expected.
3. Note scope granted.
4. Decide go or no-go with date.

## Approval gate

Stop and get an explicit yes from the user before sending a message in your name, spending credits or money, booking or cancelling, or widening a connected account's scope. A vague acknowledgement, an emoji, or silence in a busy thread is not approval for this item; the approval must name what is being approved and any ceiling that applies.

## Evidence of done

Test record with decision. Check it against the source system, not only against Poke's own summary, and keep a copy outside Poke so an account or service change cannot erase the record.

## Limits and NOT VERIFIED

- Ownership changed via the Cognition acquisition reported in July 2026; long-term product direction is NOT VERIFIED.
- This page is a method, not a guarantee: vendor-documented capabilities are claims, and reliability for this exact use is NOT VERIFIED until you have run it on low-stakes cases and inspected the evidence.
- If any step requires a capability, integration, channel, or plan entitlement that is not visible in your own account, treat it as NOT VERIFIED and use the manual fallback in the steps instead of assuming it exists.

## Related

- [Templates index](README.md) — all templates items for Poke
- [Poke overview](../README.md)
- [Capabilities](../capabilities.md) · [Pricing and limits](../pricing-and-limits.md) · [Safety and privacy](../safety-and-privacy.md) · [Sources](../sources.md)

---

Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
