# Lindy — Escalation handover

[Lindy overview](../README.md) | [prompts index](../prompts/README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

## Purpose

Hand a hard thread to a human cleanly. Written for Lindy's teammate model — Slack/Teams plus connected inbox, calendar, CRM and documents — with approval gates kept inside the prompt.

## Copy-ready prompt

```text
This thread needs a human: [thread]. Summarise what the customer asked, what you already said (quote it), what you promised, and the decision needed. Hand over to [person], stop replying on the thread, and confirm to me that you have stopped.
```

## Customise

Handover person. Replace every bracket before sending; a bracket left in is an instruction Lindy must guess at.

## Variant

Complaint variant: include sentiment and any refund/legal mention verbatim.

## Check the result

Verify the evidence Lindy returns (record link, sent copy, confirmation) in the source tool. Lindy's own documentation warns it can make mistakes; a fluent summary is not proof.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
