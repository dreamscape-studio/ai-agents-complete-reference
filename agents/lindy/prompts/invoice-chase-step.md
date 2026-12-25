# Lindy — Invoice chase, one step

[Lindy overview](../README.md) | [prompts index](../prompts/README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

## Purpose

Chase one overdue invoice at the right tone. Written for Lindy's teammate model — Slack/Teams plus connected inbox, calendar, CRM and documents — with approval gates kept inside the prompt.

## Copy-ready prompt

```text
Invoice [number] for [amount] was due [date]; this is reminder step [1/2/3]. Draft the reminder in a [friendly/firm/final] tone, attach the invoice and payment details, and check first whether a dispute or part-payment is recorded. Show me the draft; do not offer any discount or payment plan.
```

## Customise

Tone step and dispute check. Replace every bracket before sending; a bracket left in is an instruction Lindy must guess at.

## Variant

For step 3, add: state the exact next step and date if unpaid.

## Check the result

Verify the evidence Lindy returns (record link, sent copy, confirmation) in the source tool. Lindy's own documentation warns it can make mistakes; a fluent summary is not proof.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
