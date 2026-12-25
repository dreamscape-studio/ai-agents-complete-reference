# Hardening maturity

[All OpenClaw rubrics](README.md) | [OpenClaw overview](../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins. Anything not confirmed from official/public sources is marked NOT VERIFIED.

## Criterion

Exposure and access control, for a self-hosted OpenClaw install where the operator owns
configuration, backups and hardening.

| Level | Descriptor | Evidence |
|---|---|---|
| Exposed | Gateway reachable broadly, personal account, no allowlists | Bind, firewall and allowlist decisions written and tested |
| Baseline | Loopback or trusted range, dedicated account, credential register | Socket listing and permission tests on file |
| Hardened | Proxy or overlay with strong auth, quarterly access audit, incident rehearsed | Audit notes and revocation drill timed |

## Evidence to collect

Socket listings, firewall export, allowlist tables, audit dates.
