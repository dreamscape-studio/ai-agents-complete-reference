# Lindy — Integration write failing

[Lindy overview](../README.md) | [troubleshooting index](../troubleshooting/README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

## Symptom

Reads work, writes fail or land wrong.

## Fix sequence

1. Disconnect first if writes are wrong
2. Check scope, expired authorisation, plan limits
3. Test harmless write in source tool
4. Reconnect only when cause is explained
5. Record in integration test record

## Lindy-specific note

A wrong write is worse than a missed read.

## After the fix

Record the incident, the rule changed, and the harmless re-test result. If the cause is NOT VERIFIED, say so rather than inventing a root cause.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
