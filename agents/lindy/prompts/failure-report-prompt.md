# Lindy — Failure report

[Lindy overview](../README.md) | [prompts index](../prompts/README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

## Purpose

Get an honest account of a failed task. Written for Lindy's teammate model — Slack/Teams plus connected inbox, calendar, CRM and documents — with approval gates kept inside the prompt.

## Copy-ready prompt

```text
That task failed. Report: what you tried step by step, where it stopped, any messages sent or records changed, credits/money spent, and the safest next option. Do not retry any send, payment, or booking without my approval. Say plainly if the failure was your error, an integration, or my instruction.
```

## Customise

Failed task reference. Replace every bracket before sending; a bracket left in is an instruction Lindy must guess at.

## Variant

Add: what rule change would prevent a repeat.

## Check the result

Verify the evidence Lindy returns (record link, sent copy, confirmation) in the source tool. Lindy's own documentation warns it can make mistakes; a fluent summary is not proof.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
