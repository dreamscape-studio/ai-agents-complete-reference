# CrewAI — pricing and limits

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2027-01-02. Not affiliated with CrewAI or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Pricing snapshot, 2027-01-02

- Open-source framework: $0 software cost under MIT — you run it on your infrastructure and pay your model provider (checked 2027-01-02)
- CrewAI AMP Basic: free hosted tier, 50 workflow executions/month and 2 automations, hard cap with no overage purchase (official pricing page snapshot, checked 2027-01-02)
- CrewAI AMP Enterprise: custom pricing through sales, executions sized to the workflow, SSO/RBAC and dedicated VPC or self-hosted deployment
- Model tokens are always billed by your model provider; no mid-tier self-serve plan price is published (checked 2027-01-02)

Prices are a dated snapshot from official/public sources; confirm at checkout or on the official site before paying. NOT VERIFIED where marked.

## Documented limits

- Approval caution: crews can call tools and APIs autonomously — gate anything that sends, pays or deletes behind human-in-the-loop approval
- It is a developer framework: you write and maintain Python code; there is no consumer assistant app
- AMP pricing cliff: Basic stops at 50 executions/month and the next step is a custom Enterprise contract, with no published mid-tier
- Anonymous usage telemetry is collected by default in the framework; review and disable it if your policy requires
- Python version window: 3.10 or newer and below 3.14, so very new Python releases may not work yet (checked 2027-01-02)

## Cost discipline

- Decide your monthly ceiling before heavy use, not after the bill.
- Test with low-stakes tasks while you learn what CrewAI actually costs you in money, time and corrections.
- Re-check pricing monthly; agent pricing changes quietly and often.
