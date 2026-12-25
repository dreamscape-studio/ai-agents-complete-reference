# rabbit OS3 — Summarise This Meeting Recording

> Unofficial community reference, checked 2026-12-25. Not affiliated with rabbit OS3 or its maker; official sources win on conflict. Original writing under the repository MIT licence. Documented boundary: a cloud-coordinated agent across web, desktop, messaging and optional r1 hardware; a local rabbit agent on connected Windows, macOS and Linux computers working with files, apps and terminal; persistent memory and skills; image understanding and editing; small native r1 programs previewed in r1 studio; and phone calls to standard US/Canada numbers up to 15 minutes. Anything unconfirmed is marked NOT VERIFIED.

## When to use it

Summarise a meeting recording into decisions, actions, and open questions.

## Inputs to provide

- recording location
- attendees
- output format

## Copy-ready prompt

```text
Help me with: summarise this meeting recording. Summarise a meeting recording into decisions, actions, and open questions
Inputs: recording location, attendees, output format.
Work in this order: (1) extract decisions with who decided. (2) list actions with owners and dates quoted. (3) separate open questions. (4) flag unclear audio instead of guessing.
Stop and ask me before running a terminal command, deleting or overwriting files, sending or paying, widening a connected computer's access, or placing a phone call.
Report back with: meeting summary with actions. Mark anything you could not confirm NOT VERIFIED instead of guessing.
```

## Steps

1. Extract decisions with who decided.
2. List actions with owners and dates quoted.
3. Separate open questions.
4. Flag unclear audio instead of guessing.

## Approval gate

Stop and get an explicit yes from the user before running a terminal command, deleting or overwriting files, sending or paying, widening a connected computer's access, or placing a phone call. A vague acknowledgement, an emoji, or silence in a busy thread is not approval for this item; the approval must name what is being approved and any ceiling that applies.

## Evidence of done

Meeting summary with actions. Check it against the source system, not only against rabbit OS3's own summary, and keep a copy outside rabbit OS3 so an account or service change cannot erase the record.

## Limits and NOT VERIFIED

- Hybrid cloud design: chats, memory and task content pass through rabbit and the model provider even when execution is local.
- This page is a method, not a guarantee: vendor-documented capabilities are claims, and reliability for this exact use is NOT VERIFIED until you have run it on low-stakes cases and inspected the evidence.
- If any step requires a capability, integration, channel, or plan entitlement that is not visible in your own account, treat it as NOT VERIFIED and use the manual fallback in the steps instead of assuming it exists.

## Related

- [Prompts index](README.md) — all prompts items for rabbit OS3
- [rabbit OS3 overview](../README.md)
- [Capabilities](../capabilities.md) · [Pricing and limits](../pricing-and-limits.md) · [Safety and privacy](../safety-and-privacy.md) · [Sources](../sources.md)

---

Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
