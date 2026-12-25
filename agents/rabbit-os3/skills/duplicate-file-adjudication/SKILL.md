---
name: rabbit-os3-duplicate-file-adjudication
description: "Adjudicate duplicate files across machines: which copy is canonical and which can go. Use with rabbit OS3 when this exact situation recurs."
---

# rabbit OS3 — Duplicate File Adjudication

> Unofficial community reference, checked 2026-12-25. Not affiliated with rabbit OS3 or its maker; official sources win on conflict. Original writing under the repository MIT licence. Documented boundary: a cloud-coordinated agent across web, desktop, messaging and optional r1 hardware; a local rabbit agent on connected Windows, macOS and Linux computers working with files, apps and terminal; persistent memory and skills; image understanding and editing; small native r1 programs previewed in r1 studio; and phone calls to standard US/Canada numbers up to 15 minutes. Anything unconfirmed is marked NOT VERIFIED.

## When to use it

Adjudicate duplicate files across machines: which copy is canonical and which can go.

## Inputs to provide

- duplicate report
- canonical rules
- deletion approval

## Steps

1. Group duplicates by checksum where possible.
2. Propose canonical copy with reasons.
3. You approve deletions by group.
4. Verify space reclaimed and canonical copies intact.

## Approval gate

Stop and get an explicit yes from the user before running a terminal command, deleting or overwriting files, sending or paying, widening a connected computer's access, or placing a phone call. A vague acknowledgement, an emoji, or silence in a busy thread is not approval for this item; the approval must name what is being approved and any ceiling that applies.

## Evidence of done

Adjudication decisions and verification. Check it against the source system, not only against rabbit OS3's own summary, and keep a copy outside rabbit OS3 so an account or service change cannot erase the record.

## Limits and NOT VERIFIED

- The local rabbit agent is high-privilege: terminal, file and app control is powerful and risky, especially in full-access modes.
- This page is a method, not a guarantee: vendor-documented capabilities are claims, and reliability for this exact use is NOT VERIFIED until you have run it on low-stakes cases and inspected the evidence.
- If any step requires a capability, integration, channel, or plan entitlement that is not visible in your own account, treat it as NOT VERIFIED and use the manual fallback in the steps instead of assuming it exists.

## Related

- [Skills index](../../skills/README.md) — all skills items for rabbit OS3
- [rabbit OS3 overview](../../README.md)
- [Capabilities](../../capabilities.md) · [Pricing and limits](../../pricing-and-limits.md) · [Safety and privacy](../../safety-and-privacy.md) · [Sources](../../sources.md)

---

Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
