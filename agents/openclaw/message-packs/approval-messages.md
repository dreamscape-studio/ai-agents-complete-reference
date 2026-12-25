# Approval request messages

[All OpenClaw message packs](README.md) | [OpenClaw overview](../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins. Anything not confirmed from official/public sources is marked NOT VERIFIED.

## Use

Decidable requests in chat. Replace bracketed parts; keep disclosure honest about the agent and
any model provider processing messages.

## Send approval

```text
Decision: send the message below to [person]? Cost: none. Reversible: no, once sent. If you do nothing, it waits.
```

## Spend approval

```text
Decision: buy [item] for [total including fees]? Reversible until [terms]. If you do nothing, nothing is bought.
```

## Access approval

```text
Decision: grant [tool/folder] to [agent] for [task] until [date]? If you do nothing, access stays as it is.
```
