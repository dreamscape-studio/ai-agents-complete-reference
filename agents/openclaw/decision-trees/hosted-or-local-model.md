# Hosted or local model?

[All OpenClaw decision trees](README.md) | [OpenClaw overview](../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins. Anything not confirmed from official/public sources is marked NOT VERIFIED.

## Question

Where should this task class run?

### Local

Condition: Data is private and the local model passes your ten-task test

Action: Route local, audit weekly for leakage by habit

### Hosted

Condition: Task needs reasoning the local model demonstrably fumbles

Action: Route hosted with the data path written down

### Split

Condition: Private input, hard reasoning

Action: Summarise or redact locally first, then decide what may travel

## Red flags

- Choosing hosted for convenience with sensitive data and no written data path
- Assuming local means private while channels or logs still leak
