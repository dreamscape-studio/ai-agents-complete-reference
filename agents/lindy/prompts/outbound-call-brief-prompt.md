# Lindy — Outbound call brief prompt

[Lindy overview](../README.md) | [prompts index](../prompts/README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

## Purpose

Prepare a call Lindy makes for you. Written for Lindy's teammate model — Slack/Teams plus connected inbox, calendar, CRM and documents — with approval gates kept inside the prompt.

## Copy-ready prompt

```text
Call [person/company] about [purpose]. Must say: [points]. Must never promise: [list]. If voicemail, leave this message: [text] and stop. Report back the answers verbatim for [fields], including any refusal, without softening. Check calling-hours/consent rules first and tell me if anything is NOT VERIFIED.
```

## Customise

Must-say and must-not-promise lists. Replace every bracket before sending; a bracket left in is an instruction Lindy must guess at.

## Variant

Reschedule-call variant with identity check before changing a booking.

## Check the result

Verify the evidence Lindy returns (record link, sent copy, confirmation) in the source tool. Lindy's own documentation warns it can make mistakes; a fluent summary is not proof.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
