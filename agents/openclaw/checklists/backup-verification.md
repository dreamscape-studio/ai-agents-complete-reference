# Backup verification

[All OpenClaw checklists](README.md) | [OpenClaw overview](../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins. Anything not confirmed from official/public sources is marked NOT VERIFIED.

## When to use it

Proving, not assuming. Self-hosting means these checks are yours; nobody else's platform
team is running them for you.

- [ ] Manifest generated at backup time
- [ ] Hashes verified on schedule
- [ ] One copy offline or separate-account
- [ ] Restore drilled within the last quarter
- [ ] Scope includes config and inventories

## Done means

Every box checked with evidence you could show another operator, not a
feeling that it is probably fine. Anything you could not confirm is
NOT VERIFIED until checked against your installed release.
