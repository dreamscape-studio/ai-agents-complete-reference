# Reverse proxy versus private overlay

[All OpenClaw comparisons](README.md) | [OpenClaw overview](../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins. Anything not confirmed from official/public sources is marked NOT VERIFIED.

## Question

How to reach the Control UI remotely

| Option | Strengths | Watch out |
|---|---|---|
| Reverse proxy | Standard TLS and auth in front of a loopback Gateway | Certificate and proxy config to maintain |
| Private overlay | No public surface, device-based access | Every accessing device joins the overlay |

## Verdict

Either beats raw exposure; pick the one whose revocation you can perform under stress. Prices and exact feature completeness change; anything not
confirmed from official sources is NOT VERIFIED.
