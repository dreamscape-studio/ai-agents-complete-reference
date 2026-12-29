# Backup scope definition

[All OpenClaw templates](README.md) | [OpenClaw overview](../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins. Anything not confirmed from official/public sources is marked NOT VERIFIED.

## Purpose

What is backed up, what is not, and why. Keep the completed copy in plain text you own, outside agent
memory, so it survives host failure and platform exit.

## Template

```text
Included: workspace, config, memory, inventories:
Excluded and why:
Frequency and redo tolerance:
Destinations:
Offline or separate-account copy:
Manifest location:
```

## Field notes

- Included: workspace, config, memory, inventories
- Excluded and why
- Frequency and redo tolerance
- Destinations
- Offline or separate-account copy
- Manifest location

## Operator note

Frequency follows how much work you can bear to redo. Never record passwords, one-time codes or full credential values in
any template; record where a credential lives and how it is revoked instead.

## Fill-in template

| Field | Your entry |
|---|---|
| Task | backup scope |
| Goal in one sentence |  |
| Deadline |  |
| Budget / time ceiling |  |
| Inputs provided |  |
| Must never happen without my yes |  |
| Evidence of done |  |
| Review date and owner |  |
