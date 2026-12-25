# Lindy — External-safe meeting summary

[Lindy overview](../README.md) | [prompts index](../prompts/README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

## Purpose

Share notes with guests without leaking internals. Written for Lindy's teammate model — Slack/Teams plus connected inbox, calendar, CRM and documents — with approval gates kept inside the prompt.

## Copy-ready prompt

```text
From the internal notes of [meeting], produce an external-safe summary for [guest company]. Remove pricing, roadmap, internal disagreements, and anything about other customers. Show me a list of what you removed, then wait for my approval before sending.
```

## Customise

Guest company and redaction list. Replace every bracket before sending; a bracket left in is an instruction Lindy must guess at.

## Variant

Ask for a one-paragraph version for a Slack/email thread.

## Check the result

Verify the evidence Lindy returns (record link, sent copy, confirmation) in the source tool. Lindy's own documentation warns it can make mistakes; a fluent summary is not proof.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
