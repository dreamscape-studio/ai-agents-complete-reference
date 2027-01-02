# CrewAI — getting started

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2027-01-02. Not affiliated with CrewAI or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## A safe first week

1. Day 1: set up from the official link in [sources.md](sources.md); harden the account (strong password, two-factor where offered).
2. Day 2: one low-stakes real task from the [skills](skills/README.md) index; check the output against your records.
3. Day 3: test memory and correction: teach it a fact, then correct it and confirm the correction stuck.
4. Day 4: test export and deletion paths before you depend on them.
5. Day 5: run the [benchmarks](benchmarks/README.md) scorecard on your first tasks.
6. Day 6: set approval rules in writing: spending, sending, deleting always wait for your yes.
7. Day 7: decide keep, adjust or leave from evidence, not enthusiasm.

## Honest limits to plan around

- Approval caution: crews can call tools and APIs autonomously — gate anything that sends, pays or deletes behind human-in-the-loop approval
- It is a developer framework: you write and maintain Python code; there is no consumer assistant app
- AMP pricing cliff: Basic stops at 50 executions/month and the next step is a custom Enterprise contract, with no published mid-tier
- Anonymous usage telemetry is collected by default in the framework; review and disable it if your policy requires
- Python version window: 3.10 or newer and below 3.14, so very new Python releases may not work yet (checked 2027-01-02)
