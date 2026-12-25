# Docker versus native install

[All OpenClaw comparisons](README.md) | [OpenClaw overview](../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins. Anything not confirmed from official/public sources is marked NOT VERIFIED.

## Question

Which documented install path fits your operation?

| Option | Strengths | Watch out |
|---|---|---|
| Docker | Isolated dependencies, reproducible versions | Volume and networking decisions must be documented |
| Native or npm | Simpler to inspect, shares host toolchain | Host changes can break the agent; pin versions |

## Verdict

Choose by who updates the host and how rollback works, not by fashion. Exact steps per release: NOT VERIFIED here. Prices and exact feature completeness change; anything not
confirmed from official sources is NOT VERIFIED.
