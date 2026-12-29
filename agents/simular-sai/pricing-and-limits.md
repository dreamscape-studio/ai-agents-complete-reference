# Simular Sai — pricing and limits

[All agents](../README.md) | [Repository home](../../README.md)

[Overview](README.md) | [Capabilities](capabilities.md) | [Channels and integrations](channels-and-integrations.md) | **Pricing and limits** | [Getting started](getting-started.md) | [Prompts](prompts.md) | [Templates](templates.md) | [Checklists](checklists.md) | [Safety and privacy](safety-and-privacy.md) | [Sources](sources.md)

> Unofficial community reference, checked 2026-12-29. Not affiliated with Simular Inc. or Sai. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Vendor benchmark and efficiency figures are labelled vendor-reported.

Prices below are the official list checked 2026-12-29 at [sai.work/pricing](https://www.sai.work/pricing). Sai and the Sai API share the same plans and credits. Confirm at checkout; prices change.

| Plan | Price (USD) | What is documented |
|---|---:|---|
| Explore | $0 | Daily credit allowance (amount NOT VERIFIED), limited access to a cloud Windows computer, create/test workflows, community support |
| Pay as you go | $50/month | 50,000 credits/month ($50 of usage) for AI models + computer time; dedicated Windows/Linux cloud computer billed only while it runs, up to 5 at once; or own Mac/Windows with only AI usage counted; top up any time; cancel any time |
| Sai Unlimited | $500/month | Unlimited AI usage within fair-use guidelines; heavy use may shift to efficiency-optimized mode but does not stop; always-on cloud computer (Windows/Linux) or BYOD; one workspace; concierge included |
| Enterprise | Custom | Everything in Unlimited plus managed scaling, dedicated account team, SSO/RBAC/SOC 2, custom integrations, SLA guarantees |

## Credit mechanics

- 50,000 credits = $50 of usage implies 1 credit = $0.001 of metered usage (arithmetic from the published figures).
- Credits cover both model usage and cloud computer time on Pay as you go; on your own device only AI usage counts.
- Vendor-reported repeat-run savings (compiled replay, 90%+ fewer tokens on long-horizon tasks) would make routines cheaper than first runs — measure your own History/usage rather than budgeting on the claim.
- NOT VERIFIED: free daily credit amount, credit expiry/rollover, top-up unit price, per-minute computer rates, fair-use thresholds, refund terms, taxes, regional pricing.

## Limits that shape planning

- Up to 5 simultaneous cloud computers on Pay as you go; Unlimited covers one workspace (extra workspaces upgraded separately).
- BYOD runs stop when the device sleeps or the Sai Agent is not running.
- No macOS cloud computer documented; Mac-only software needs your own Mac.
- Benchmark cost context (vendor-reported): $14.34 average API cost per OSWorld 2.1 long task — a reminder that long, model-heavy first runs are the expensive ones; short routines should cost far less, but your mileage is NOT VERIFIED until measured.
- A stable public API, where one exists, is usually cheaper than GUI operation; Sai earns its cost where work spans apps or has no API (Simular's own guidance).

## Pricing snapshot (data file)

Dated snapshot lines recorded in `data/agents.json`, checked 2026-12-29; confirm on the official pricing page before paying.

- Explore: $0, daily credit allowance, limited cloud Windows computer access, create/test workflows, community support (checked 2026-12-29)
- Pay as you go: $50/month, 50,000 credits/month for AI models and computer time; top up anytime, cancel anytime
- Sai Unlimited: $500/month, unlimited AI usage within fair-use guidelines, always-on cloud computer or BYOD, one workspace, Concierge included
- Enterprise: custom pricing, SSO/RBAC/SOC 2, custom integrations, SLA guarantees
