# OpenClaw — Cost Models

[OpenClaw overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins.

8 original cost models entries for OpenClaw, each with when-to-use, inputs, steps, an approval gate, evidence of done, and limits marked NOT VERIFIED where unconfirmed. Count: 8.

- [Cost model: third-party skill vetting before install](cost-models-skill-install-vetting.md) — Reading a skill's code and permissions before it runs on your host.
- [Cost model: plugin permission review](cost-models-plugin-permission-review.md) — Checking what a plugin can read, write, and send.
- [Cost model: workspace memory file curation](cost-models-workspace-memory-curation.md) — Keeping memory files accurate, deduplicated, and reviewable.
- [Cost model: scheduled background operation](cost-models-scheduled-background-jobs.md) — Recurring checks that run through the gateway while you are away.
- [Cost model: iPhone or iPad pairing scope](cost-models-iphone-pairing.md) — Pairing a device for notifications or control with narrow scope.
- [Cost model: model provider sign-in and API keys](cost-models-model-provider-keys.md) — Choosing provider sign-in, api keys, or cli login reuse.
- [Cost model: local model routing for private tasks](cost-models-local-model-routing.md) — Running a local model for tasks that must not leave the host.
- [Cost model: Docker install path upkeep](cost-models-docker-install-path.md) — Running openclaw in docker with volumes and updates planned.
