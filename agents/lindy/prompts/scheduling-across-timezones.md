# Lindy — Scheduling across time zones

[Lindy overview](../README.md) | [prompts index](../prompts/README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

## Purpose

Book without timezone errors. Written for Lindy's teammate model — Slack/Teams plus connected inbox, calendar, CRM and documents — with approval gates kept inside the prompt.

## Copy-ready prompt

```text
Schedule a [length] meeting with [people] in [time zones]. Propose three slots inside everyone's hours ([hours]), state each slot in every attendee's local time with the full date, and book only the slot [person] confirms. Include an agenda line: [agenda].
```

## Customise

Attendees, hours, agenda. Replace every bracket before sending; a bracket left in is an instruction Lindy must guess at.

## Variant

Add buffer rules: no meetings within [minutes] of an existing one.

## Check the result

Verify the evidence Lindy returns (record link, sent copy, confirmation) in the source tool. Lindy's own documentation warns it can make mistakes; a fluent summary is not proof.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
