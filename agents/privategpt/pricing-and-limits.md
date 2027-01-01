# PrivateGPT — pricing and limits

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2027-01-01. Not affiliated with PrivateGPT or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Pricing snapshot, 2027-01-01

- PrivateGPT open source: $0 software cost under Apache-2.0 — you pay for hardware/hosting and the local models you run
- Inference cost: no per-token vendor bill with local models, but GPU/CPU capacity, storage and operations are your cost; sizing figures NOT VERIFIED
- Zylon enterprise platform (deployment, governance, user management, auditability, support): quote-based; pricing NOT VERIFIED, not claimed here
- Hosted/cloud PrivateGPT offering: none verified as of 2027-01-01; treat any hosted claim as NOT VERIFIED

Prices are a dated snapshot from official/public sources; confirm at checkout or on the official site before paying. NOT VERIFIED where marked.

## Documented limits

- Approval caution: approve it only for its narrow scope — private document Q&A/RAG backends; it is not a general assistant, has no consumer app, and the workbench UI is a demonstrator, not the product
- It runs no models itself: you must provision, size and maintain an inference server plus an embedding model, and answer quality is capped by the local models you can afford to run
- No OAuth or organisation management in the open layer (per the project's compatibility table); multi-user governance means building it yourself or buying Zylon
- Web search/fetch and code-execution tools can break the privacy boundary if enabled carelessly; each tool needs an explicit data-flow decision
- Enterprise features (RBAC, LDAP/AD, audit logs, air-gapped operation, support) belong to the commercial Zylon platform; open-core limits must be checked before committing

## Cost discipline

- Decide your monthly ceiling before heavy use, not after the bill.
- Test with low-stakes tasks while you learn what PrivateGPT actually costs you in money, time and corrections.
- Re-check pricing monthly; agent pricing changes quietly and often.
