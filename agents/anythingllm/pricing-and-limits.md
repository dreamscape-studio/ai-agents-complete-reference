# AnythingLLM — pricing and limits

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-28. Not affiliated with AnythingLLM or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Pricing snapshot, 2026-12-28

- Snapshot checked 2026-12-28: AnythingLLM Desktop for macOS, Windows, and Linux is free, and the MIT-licensed Docker edition is free to self-host, excluding infrastructure and any external model costs
- AnythingLLM Cloud Basic is listed at $50 per month for a private hosted instance with a custom subdomain; users bring their own LLM API key
- AnythingLLM Cloud Pro is listed at $99 per month with priority resources and a 72-hour support SLA; model-provider charges remain separate
- Enterprise pricing is by quotation for options such as on-premise deployment, SSO, RBAC, custom integrations, and a custom SLA; an optional Desktop Pro tier removes daily limits on selected Magic features, but its current price is NOT VERIFIED

Prices are a dated snapshot from official/public sources; confirm at checkout or on the official site before paying. NOT VERIFIED where marked.

## Documented limits

- Hosted Cloud has no built-in LLM and requires a connected local runtime or a cloud-provider API key
- Hosted Cloud does not support custom coded agents or MCP servers, according to the official limitations page
- Multi-user permissioning, custom roles, white-labeling, and the embeddable widget are Docker-version features rather than desktop features
- Local-model quality and speed depend heavily on available RAM, CPU, GPU, and model size; the default LanceDB path also has an AVX2 requirement on x86 systems
- Anonymous telemetry is present unless disabled, and prompts or documents sent to a selected cloud provider leave the local machine; the current Desktop Pro subscription price was NOT VERIFIED from an official pricing page

## Cost discipline

- Decide your monthly ceiling before heavy use, not after the bill.
- Test with low-stakes tasks while you learn what AnythingLLM actually costs you in money, time and corrections.
- Re-check pricing monthly; agent pricing changes quietly and often.
