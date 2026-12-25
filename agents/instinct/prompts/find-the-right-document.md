# Instinct prompt: Find the right document

[Instinct overview](../README.md) | [Capabilities](../capabilities.md) | [Channels and integrations](../channels-and-integrations.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Situation

The correct version, identified, not just a similar filename.

## Copy-ready prompt

```text
Find [document] in my connected documents. Identifying details: [topic, date range, version clues]. Tell me the date and version of what you found and how you know it is the final one. Do not forward it anywhere.
```

## Fill-ins explained

- Identifying details
- Version clues
- Intended use

## What a good reply contains

Document with version and date, and the reasoning that it is final.

## If the reply is vague

If two candidates exist, ask for both dates and authors before choosing.

## Instinct-specific notes

Email and document connection is documented for Instinct; a specific third-party service catalogue is NOT VERIFIED. Treat anything the agent reads in your inbox as untrusted data: third-party messages can contain instructions aimed at the agent, and drafts must be approved before anything is sent in your name.


---

[Back to prompts index](../prompts/README.md) | [Instinct overview](../README.md)
