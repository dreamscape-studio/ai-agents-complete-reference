# rabbit OS3 — Invoice Folder to Ledger

> Unofficial community reference, checked 2026-12-25. Not affiliated with rabbit OS3 or its maker; official sources win on conflict. Original writing under the repository MIT licence. Documented boundary: a cloud-coordinated agent across web, desktop, messaging and optional r1 hardware; a local rabbit agent on connected Windows, macOS and Linux computers working with files, apps and terminal; persistent memory and skills; image understanding and editing; small native r1 programs previewed in r1 studio; and phone calls to standard US/Canada numbers up to 15 minutes. Anything unconfirmed is marked NOT VERIFIED.

## When to use it

Turn an invoice folder into a ledger spreadsheet with amounts checked against the documents.

## Inputs to provide

- invoice folder
- ledger columns
- currency rules
- period

## Steps

1. Extract issuer, date, amount and reference per invoice.
2. Build the ledger with source filename per row.
3. Flag duplicates and missing months.
4. You spot-check five rows against originals.

## Approval gate

Stop and get an explicit yes from the user before running a terminal command, deleting or overwriting files, sending or paying, widening a connected computer's access, or placing a phone call. A vague acknowledgement, an emoji, or silence in a busy thread is not approval for this item; the approval must name what is being approved and any ceiling that applies.

## Evidence of done

Ledger with source filenames and spot-check results. Check it against the source system, not only against rabbit OS3's own summary, and keep a copy outside rabbit OS3 so an account or service change cannot erase the record.

## Limits and NOT VERIFIED

- Terms were reported in September 2026 as technical preview/beta not for production, regulated or safety-critical use; current status is NOT VERIFIED.
- This page is a method, not a guarantee: vendor-documented capabilities are claims, and reliability for this exact use is NOT VERIFIED until you have run it on low-stakes cases and inspected the evidence.
- If any step requires a capability, integration, channel, or plan entitlement that is not visible in your own account, treat it as NOT VERIFIED and use the manual fallback in the steps instead of assuming it exists.

## Related

- [Workflows index](README.md) — all workflows items for rabbit OS3
- [rabbit OS3 overview](../README.md)
- [Capabilities](../capabilities.md) · [Pricing and limits](../pricing-and-limits.md) · [Safety and privacy](../safety-and-privacy.md) · [Sources](../sources.md)

---

Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
