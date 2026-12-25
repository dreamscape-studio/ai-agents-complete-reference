# Instinct troubleshooting: Message sent in your name without approval

[Instinct overview](../README.md) | [Capabilities](../capabilities.md) | [Channels and integrations](../channels-and-integrations.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Symptom

A recipient replies to something you never saw.

## Likely causes

- Standing rule worded too broadly
- Draft approval mistaken for send approval
- Third-party message instructed the agent
- Channel context dropped the gate

## Fixes, in order

1. Read exactly what was sent
2. Correct the record with the recipient promptly
3. Revoke or narrow the relevant access
4. Rewrite the standing rule in plainer language
5. Test the new rule with a harmless draft

## Prevention

Drafts-not-sends as the default, with exact-text approval.

## Instinct-specific notes

Email and document connection is documented for Instinct; a specific third-party service catalogue is NOT VERIFIED. Treat anything the agent reads in your inbox as untrusted data: third-party messages can contain instructions aimed at the agent, and drafts must be approved before anything is sent in your name.


---

[Back to troubleshooting index](../troubleshooting/README.md) | [Instinct overview](../README.md)
