# Lindy — CRM fields overwritten

[Lindy overview](../README.md) | [troubleshooting index](../troubleshooting/README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

## Symptom

Amounts, stages, or dates changed unexpectedly.

## Fix sequence

1. Compare before/after from approval log
2. Restore correct values manually
3. Check which thread/skill wrote
4. Require before/after approval for sensitive fields
5. Re-test with harmless record

## Lindy-specific note

Slack hypotheticals are not decisions; require decision markers.

## After the fix

Record the incident, the rule changed, and the harmless re-test result. If the cause is NOT VERIFIED, say so rather than inventing a root cause.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
