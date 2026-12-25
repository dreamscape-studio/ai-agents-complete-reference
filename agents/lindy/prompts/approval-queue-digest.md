# Lindy — Approval queue digest

[Lindy overview](../README.md) | [prompts index](../prompts/README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

## Purpose

Clear pending approvals before they go stale. Written for Lindy's teammate model — Slack/Teams plus connected inbox, calendar, CRM and documents — with approval gates kept inside the prompt.

## Copy-ready prompt

```text
Show my pending approvals oldest-first: action, recipient/record, cost or impact, who must approve, and when each expires. Expire anything older than [hours] and re-draft it instead of executing. Group low-risk items; isolate anything involving money, external sends, or deletions.
```

## Customise

Expiry window. Replace every bracket before sending; a bracket left in is an instruction Lindy must guess at.

## Variant

Channel variant: post the digest where approvers actually read.

## Check the result

Verify the evidence Lindy returns (record link, sent copy, confirmation) in the source tool. Lindy's own documentation warns it can make mistakes; a fluent summary is not proof.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
