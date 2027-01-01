# PrivateGPT — getting started

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2027-01-01. Not affiliated with PrivateGPT or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## A safe first week

1. Day 1: set up from the official link in [sources.md](sources.md); harden the account (strong password, two-factor where offered).
2. Day 2: one low-stakes real task from the [skills](skills/README.md) index; check the output against your records.
3. Day 3: test memory and correction: teach it a fact, then correct it and confirm the correction stuck.
4. Day 4: test export and deletion paths before you depend on them.
5. Day 5: run the [benchmarks](benchmarks/README.md) scorecard on your first tasks.
6. Day 6: set approval rules in writing: spending, sending, deleting always wait for your yes.
7. Day 7: decide keep, adjust or leave from evidence, not enthusiasm.

## Honest limits to plan around

- Approval caution: approve it only for its narrow scope — private document Q&A/RAG backends; it is not a general assistant, has no consumer app, and the workbench UI is a demonstrator, not the product
- It runs no models itself: you must provision, size and maintain an inference server plus an embedding model, and answer quality is capped by the local models you can afford to run
- No OAuth or organisation management in the open layer (per the project's compatibility table); multi-user governance means building it yourself or buying Zylon
- Web search/fetch and code-execution tools can break the privacy boundary if enabled carelessly; each tool needs an explicit data-flow decision
- Enterprise features (RBAC, LDAP/AD, audit logs, air-gapped operation, support) belong to the commercial Zylon platform; open-core limits must be checked before committing
