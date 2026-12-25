# rabbit OS3 — Backup Age Watchdog

> Unofficial community reference, checked 2026-12-25. Not affiliated with rabbit OS3 or its maker; official sources win on conflict. Original writing under the repository MIT licence. Documented boundary: a cloud-coordinated agent across web, desktop, messaging and optional r1 hardware; a local rabbit agent on connected Windows, macOS and Linux computers working with files, apps and terminal; persistent memory and skills; image understanding and editing; small native r1 programs previewed in r1 studio; and phone calls to standard US/Canada numbers up to 15 minutes. Anything unconfirmed is marked NOT VERIFIED.

## When to use it

Automate a watchdog that reports when any connected machine's backup goes stale.

## Inputs to provide

- machine list
- backup locations
- staleness threshold

## Steps

1. Check backup age per machine on a schedule.
2. Alert only past your threshold with machine named.
3. Include last successful restore test date.
4. Stay silent when all are fresh.

## Approval gate

Stop and get an explicit yes from the user before running a terminal command, deleting or overwriting files, sending or paying, widening a connected computer's access, or placing a phone call. A vague acknowledgement, an emoji, or silence in a busy thread is not approval for this item; the approval must name what is being approved and any ceiling that applies.

## Evidence of done

Staleness alerts with machine names. Check it against the source system, not only against rabbit OS3's own summary, and keep a copy outside rabbit OS3 so an account or service change cannot erase the record.

## Limits and NOT VERIFIED

- Phone calls are limited to standard US/Canada numbers, maximum 15 minutes per call; other destinations are NOT VERIFIED.
- This page is a method, not a guarantee: vendor-documented capabilities are claims, and reliability for this exact use is NOT VERIFIED until you have run it on low-stakes cases and inspected the evidence.
- If any step requires a capability, integration, channel, or plan entitlement that is not visible in your own account, treat it as NOT VERIFIED and use the manual fallback in the steps instead of assuming it exists.

## Related

- [Automations index](README.md) — all automations items for rabbit OS3
- [rabbit OS3 overview](../README.md)
- [Capabilities](../capabilities.md) · [Pricing and limits](../pricing-and-limits.md) · [Safety and privacy](../safety-and-privacy.md) · [Sources](../sources.md)

---

Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
