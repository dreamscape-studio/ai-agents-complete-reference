# Poke — Before Kitchen Integration

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke or its maker; official sources win on conflict. Original writing under the repository MIT licence. Documented boundary: messaging-native use in familiar messaging apps; email and calendar management across Google and Microsoft accounts; reminders, proactive updates and Recipes; Poke Kitchen / MCP custom integrations; web search, tables/charts and PDF work per release notes; a claimable @poke.com address; and Poke Human errands on Ultra. Anything unconfirmed is marked NOT VERIFIED.

## When to use it

Checks before activating a Poke Kitchen integration.

## Inputs to provide

- scope sheet
- test record
- kill switch
- data fields

## Checklist

- [ ] Confirm one job, named inputs, one output
- [ ] Run test record and inspect output
- [ ] Verify kill switch works
- [ ] Document data flow
- [ ] Confirm the approval gate held: nothing proceeded past sending a message in your name, spending credits or money, booking or cancelling, or widening a connected account's scope without an explicit yes
- [ ] File the evidence outside Poke: integration activation record

## Steps

1. Confirm one job, named inputs, one output.
2. Run test record and inspect output.
3. Verify kill switch works.
4. Document data flow.

## Approval gate

Stop and get an explicit yes from the user before sending a message in your name, spending credits or money, booking or cancelling, or widening a connected account's scope. A vague acknowledgement, an emoji, or silence in a busy thread is not approval for this item; the approval must name what is being approved and any ceiling that applies.

## Evidence of done

Integration activation record. Check it against the source system, not only against Poke's own summary, and keep a copy outside Poke so an account or service change cannot erase the record.

## Limits and NOT VERIFIED

- Ownership changed via the Cognition acquisition reported in July 2026; long-term product direction is NOT VERIFIED.
- This page is a method, not a guarantee: vendor-documented capabilities are claims, and reliability for this exact use is NOT VERIFIED until you have run it on low-stakes cases and inspected the evidence.
- If any step requires a capability, integration, channel, or plan entitlement that is not visible in your own account, treat it as NOT VERIFIED and use the manual fallback in the steps instead of assuming it exists.

## Related

- [Checklists index](README.md) — all checklists items for Poke
- [Poke overview](../README.md)
- [Capabilities](../capabilities.md) · [Pricing and limits](../pricing-and-limits.md) · [Safety and privacy](../safety-and-privacy.md) · [Sources](../sources.md)

---

Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
