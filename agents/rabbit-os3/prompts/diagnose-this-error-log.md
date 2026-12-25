# rabbit OS3 — Diagnose This Error Log

> Unofficial community reference, checked 2026-12-25. Not affiliated with rabbit OS3 or its maker; official sources win on conflict. Original writing under the repository MIT licence. Documented boundary: a cloud-coordinated agent across web, desktop, messaging and optional r1 hardware; a local rabbit agent on connected Windows, macOS and Linux computers working with files, apps and terminal; persistent memory and skills; image understanding and editing; small native r1 programs previewed in r1 studio; and phone calls to standard US/Canada numbers up to 15 minutes. Anything unconfirmed is marked NOT VERIFIED.

## When to use it

Diagnose an error log into likely causes and safe next steps.

## Inputs to provide

- log file
- time window
- system context

## Copy-ready prompt

```text
Help me with: diagnose this error log. Diagnose an error log into likely causes and safe next steps
Inputs: log file, time window, system context.
Work in this order: (1) quote the first error and its timestamp. (2) group repeats with counts. (3) rank likely causes with evidence. (4) propose diagnostic steps without running them.
Stop and ask me before running a terminal command, deleting or overwriting files, sending or paying, widening a connected computer's access, or placing a phone call.
Report back with: diagnosis with quoted evidence. Mark anything you could not confirm NOT VERIFIED instead of guessing.
```

## Steps

1. Quote the first error and its timestamp.
2. Group repeats with counts.
3. Rank likely causes with evidence.
4. Propose diagnostic steps without running them.

## Approval gate

Stop and get an explicit yes from the user before running a terminal command, deleting or overwriting files, sending or paying, widening a connected computer's access, or placing a phone call. A vague acknowledgement, an emoji, or silence in a busy thread is not approval for this item; the approval must name what is being approved and any ceiling that applies.

## Evidence of done

Diagnosis with quoted evidence. Check it against the source system, not only against rabbit OS3's own summary, and keep a copy outside rabbit OS3 so an account or service change cannot erase the record.

## Limits and NOT VERIFIED

- The connected-computer ceiling is reported as up to 20 per account in current support/secondary reporting while earlier launch material said five; check your own settings.
- This page is a method, not a guarantee: vendor-documented capabilities are claims, and reliability for this exact use is NOT VERIFIED until you have run it on low-stakes cases and inspected the evidence.
- If any step requires a capability, integration, channel, or plan entitlement that is not visible in your own account, treat it as NOT VERIFIED and use the manual fallback in the steps instead of assuming it exists.

## Related

- [Prompts index](README.md) — all prompts items for rabbit OS3
- [rabbit OS3 overview](../README.md)
- [Capabilities](../capabilities.md) · [Pricing and limits](../pricing-and-limits.md) · [Safety and privacy](../safety-and-privacy.md) · [Sources](../sources.md)

---

Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
