# Lindy — Integration, MCP/API, or browser?

[Lindy overview](../README.md) | [decision-trees index](../decision-trees/README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

## Question

How should Lindy reach this tool?

## Branches

1. Catalogue integration exists? -> Use it, narrowest scope.
2. No integration but API/MCP available? -> Dedicated scoped credential, test reads first.
3. Only a website? -> Browser task with saved-login decision and evidence requirement.
4. Site is banking/primary email/admin? -> Do not connect
5. human does it.

## Rule of thumb

Each step down this tree widens risk; stop at the first workable rung.

## Record the decision

Write the branch you took and why in the task brief or channel charter, so the next teammate does not re-litigate it in a shared thread.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
