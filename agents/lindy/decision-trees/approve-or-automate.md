# Lindy — Approve each time or automate?

[Lindy overview](../README.md) | [decision-trees index](../decision-trees/README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

## Question

How much autonomy has this workflow earned?

## Branches

1. Does it send externally, spend, or write records? -> Approval gate until a long clean record.
2. Has it run 20+ times with zero edits? -> Consider batch approval for low-risk items.
3. Is an error reversible in minutes? -> Automate with logging.
4. Is an error a customer, money, or legal problem? -> Keep the gate permanently.

## Rule of thumb

Autonomy is earned per workflow, not granted to the agent in general.

## Record the decision

Write the branch you took and why in the task brief or channel charter, so the next teammate does not re-litigate it in a shared thread.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
