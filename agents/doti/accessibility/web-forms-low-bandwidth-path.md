# Web Form Filling Accessibility: Low-bandwidth Path

[Doti overview](../README.md) | [Accessibility index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for low-bandwidth path work centred on web form filling. Documented basis: Doti opens real websites and fills forms, depending on the site. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Site, account needed and fields involved
- Data the form may receive versus must never receive
- Submission consequence (reversible or not)
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Barrier and setup
Name the exact barrier (low-bandwidth path) and the assistive setup you will test with. Where Doti's support for that setup is not documented in the overview pages, treat it as NOT VERIFIED and test before depending on it.

## Test sequence
1. Have Doti prepare the form and screenshot or summarise every field
2. Review field by field before submission
3. Keep the confirmation page or email outside the thread

## Fallback path
Keep a second route to the same outcome (another channel, a human, or a manual step) and write down when to switch. An accessible path that fails silently is worse than a slower path that reports.

## Approval gate
Submitting any form waits for your yes on the exact field values. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Submission confirmation saved outside the message thread. Check it against the source system, not against Doti's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: A form submitted with a wrong date, name spelling or plan tier.
- NOT VERIFIED: models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Doti. Doti is a hosted service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability. Confirm against official sources before relying on them.
