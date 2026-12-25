# Remote-access hardening pack

[All OpenClaw bundles](../README.md) | [OpenClaw overview](../../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins. Anything not confirmed from official/public sources is marked NOT VERIFIED.

## Who this is for

Reaching the Control UI away from home, safely. OpenClaw is open-source (MIT) and self-hosted; this bundle groups
the operator material that audience needs first.

## Included

- reverse-proxy-decision
- tls-and-remote-access
- firewall-rule-review
- paired-device-review prompt
- channel-failure-fallback

Find skills under [../../skills/](../../skills/README.md), prompts under
[../../prompts/](../../prompts/README.md) and templates under
[../../templates/](../../templates/README.md).

## First week

Choose proxy or overlay, bind the Gateway to loopback, test from outside the network.

## Guardrail

Never forward a router port straight to the Gateway.
