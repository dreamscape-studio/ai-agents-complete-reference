# Lindy — Prospect research note

[Lindy overview](../README.md) | [prompts index](../prompts/README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

## Purpose

Personalise outreach from verified facts only. Written for Lindy's teammate model — Slack/Teams plus connected inbox, calendar, CRM and documents — with approval gates kept inside the prompt.

## Copy-ready prompt

```text
Research [prospect/company] from public sources. Give me at most five facts, each with source link and date. Mark anything you cannot verify as NOT VERIFIED and exclude it from the draft. Then draft a short outreach using at most two verified facts. Do not send.
```

## Customise

Prospect and approved sources. Replace every bracket before sending; a bracket left in is an instruction Lindy must guess at.

## Variant

Batch version: one note per prospect, same format, flag duplicates.

## Check the result

Verify the evidence Lindy returns (record link, sent copy, confirmation) in the source tool. Lindy's own documentation warns it can make mistakes; a fluent summary is not proof.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
