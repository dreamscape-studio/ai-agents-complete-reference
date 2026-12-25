# Poke — Summarise This PDF with Pages

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke or its maker; official sources win on conflict. Original writing under the repository MIT licence. Documented boundary: messaging-native use in familiar messaging apps; email and calendar management across Google and Microsoft accounts; reminders, proactive updates and Recipes; Poke Kitchen / MCP custom integrations; web search, tables/charts and PDF work per release notes; a claimable @poke.com address; and Poke Human errands on Ultra. Anything unconfirmed is marked NOT VERIFIED.

## When to use it

Summarise a PDF with page pointers for every claim.

## Inputs to provide

- PDF attachment
- questions to answer
- length

## Copy-ready prompt

```text
Help me with: summarise this pdf with pages. Summarise a PDF with page pointers for every claim
Inputs: PDF attachment, questions to answer, length.
Work in this order: (1) answer my questions from the PDF only. (2) cite the page for every figure and date. (3) list caveats the document states. (4) mark anything not in the document NOT VERIFIED.
Stop and ask me before sending a message in your name, spending credits or money, booking or cancelling, or widening a connected account's scope.
Report back with: page-cited PDF summary. Mark anything you could not confirm NOT VERIFIED instead of guessing.
```

## Steps

1. Answer my questions from the PDF only.
2. Cite the page for every figure and date.
3. List caveats the document states.
4. Mark anything not in the document NOT VERIFIED.

## Approval gate

Stop and get an explicit yes from the user before sending a message in your name, spending credits or money, booking or cancelling, or widening a connected account's scope. A vague acknowledgement, an emoji, or silence in a busy thread is not approval for this item; the approval must name what is being approved and any ceiling that applies.

## Evidence of done

Page-cited PDF summary. Check it against the source system, not only against Poke's own summary, and keep a copy outside Poke so an account or service change cannot erase the record.

## Limits and NOT VERIFIED

- Ownership changed via the Cognition acquisition reported in July 2026; long-term product direction is NOT VERIFIED.
- This page is a method, not a guarantee: vendor-documented capabilities are claims, and reliability for this exact use is NOT VERIFIED until you have run it on low-stakes cases and inspected the evidence.
- If any step requires a capability, integration, channel, or plan entitlement that is not visible in your own account, treat it as NOT VERIFIED and use the manual fallback in the steps instead of assuming it exists.

## Related

- [Prompts index](README.md) — all prompts items for Poke
- [Poke overview](../README.md)
- [Capabilities](../capabilities.md) · [Pricing and limits](../pricing-and-limits.md) · [Safety and privacy](../safety-and-privacy.md) · [Sources](../sources.md)

---

Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
