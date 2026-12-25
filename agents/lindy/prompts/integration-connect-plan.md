# Lindy — Integration connect plan

[Lindy overview](../README.md) | [prompts index](../prompts/README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

## Purpose

Sequence connections by sensitivity. Written for Lindy's teammate model — Slack/Teams plus connected inbox, calendar, CRM and documents — with approval gates kept inside the prompt.

## Copy-ready prompt

```text
Plan how to connect these tools: [tools]. Order them least to most sensitive, state the narrowest scope for each, one harmless test task per tool, and how to revoke each. Calendar before email, email before CRM, anything financial last. Do not connect anything yet.
```

## Customise

Tool list. Replace every bracket before sending; a bracket left in is an instruction Lindy must guess at.

## Variant

Add MCP/API-key alternatives where no catalogue integration exists.

## Check the result

Verify the evidence Lindy returns (record link, sent copy, confirmation) in the source tool. Lindy's own documentation warns it can make mistakes; a fluent summary is not proof.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
