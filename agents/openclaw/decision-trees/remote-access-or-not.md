# Remote access or local-only?

[All OpenClaw decision trees](README.md) | [OpenClaw overview](../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins. Anything not confirmed from official/public sources is marked NOT VERIFIED.

## Question

Should the Control UI answer beyond your network?

### Local-only

Condition: You only operate from home

Action: Bind to loopback; skip proxy and TLS entirely

### Overlay or proxy

Condition: You genuinely need phone access away

Action: Authenticated proxy or private overlay, Gateway on loopback, TLS with calendared expiry

### Never

Condition: Port-forwarding straight to the Gateway is the plan

Action: Stop; that is exposure without a boundary

## Red flags

- Curiosity dressed as need
- Authentication you cannot revoke in minutes
