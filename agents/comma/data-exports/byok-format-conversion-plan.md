# Bring Your Own Key Data Exports: Format Conversion Plan

[Comma overview](../README.md) | [Data Exports index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for format conversion plan work centred on bring your own key. Documented basis: your own API key, ChatGPT or Claude plan can power advanced models. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Provider, key scope and where the key is stored
- Monthly spend cap at the provider, not only in Comma
- Which tasks may use the key
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## What to request
Ask for bring your own key data in a machine-readable format, plus a human-readable summary. If no export path is documented in the overview pages, that absence is itself the finding: mark it NOT VERIFIED and ask support in writing.

## Sequence
1. Set a hard cap in the provider console before first use
2. Run one task and reconcile provider usage against the report
3. Rotate the key once to prove rotation is painless

## Completeness check
Count records, spot-check the oldest and newest items, and open the files without Comma. An export you cannot open is not an exit plan.

## Approval gate
Key creation, rotation and cap changes are yours alone; never paste keys into chat. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Provider usage page matching the task report within rounding. Check it against the source system, not against Comma's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: An uncapped key turning a runaway Loop into a real bill.
- NOT VERIFIED: exact UI labels, quotas and channel parity beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.
