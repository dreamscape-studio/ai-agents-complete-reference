# Calendar Slot Finding Data Exports: Full Account Export Request

[Doti overview](../README.md) | [Data Exports index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for full account export request work centred on calendar slot finding. Documented basis: Doti finds open slots and can send invites with meeting links. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Calendars visible and working-hours rules
- Buffers, travel time and timezone handling
- Who may be invited without asking
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## What to request
Ask for calendar slot finding data in a machine-readable format, plus a human-readable summary. If no export path is documented in the overview pages, that absence is itself the finding: mark it NOT VERIFIED and ask support in writing.

## Sequence
1. Start with slot proposals only, no invites
2. Approve invite text, attendees and link before sending
3. Audit one week of created events

## Completeness check
Count records, spot-check the oldest and newest items, and open the files without Doti. An export you cannot open is not an exit plan.

## Approval gate
Sending invites or moving events waits for your confirmation. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Week audit of events created, moved or declined. Check it against the source system, not against Doti's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Invites sent to the wrong person with a similar name.
- NOT VERIFIED: models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Doti. Doti is a hosted service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability. Confirm against official sources before relying on them.
