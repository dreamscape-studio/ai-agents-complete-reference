# Backup terms

[All OpenClaw glossaries](README.md) | [OpenClaw overview](../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins. Anything not confirmed from official/public sources is marked NOT VERIFIED.

## Scope

Copies, manifests and drills, in the context of a self-hosted OpenClaw Gateway.

| Term | Meaning |
|---|---|
| Manifest | A list of backed-up paths, sizes and hashes used to verify completeness. |
| Hash verification | Recomputing file hashes and comparing with the manifest to detect corruption or tampering. |
| Restore drill | Rebuilding into throwaway ground to prove a backup produces a working agent. |
| Snapshot | A dated copy of config and versions taken before a change, making it reversible. |
| Redo tolerance | How much work you can bear to recreate, which sets backup frequency. |
| Exit plan | The inventory and steps for leaving the platform or a provider without losing work. |
