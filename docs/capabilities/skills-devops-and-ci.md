# DevOps and CI skills

> Part of the unofficial Muse reference — capabilities. Availability varies by plan, region, connected accounts, and permissions; check your own account for current status.

## What it is

DevOps and CI skills automate the path from commit to running software: pipelines, infrastructure as code, containers, monitoring, and incident response. The goal is repeatable, observable releases where a red gate blocks shipping and nobody weakens the gate to pass.

## What you can ask

- "Design a CI pipeline for this repo: lint, tests, build, artefact, deploy, with caching notes."
- "Explain why this pipeline failed from the log; separate root cause from noise."
- "Draft infrastructure as code for this small service with variables for environment differences."
- "Write a runbook for this alert: checks in order, likely causes, escalation path."
- "Review this container setup for image size, user permissions, and secret handling."
- "Plan a zero-downtime deploy with health checks and automatic rollback triggers."

## How it works

- Automate the checklist you already trust; do not automate chaos.
- Make gates honest: failing tests block release, and exit codes are never swallowed.
- Log and monitor before optimising; measure, then change one thing.

## Limits and approvals

- Production changes need backups, rollback plans, and human approval for irreversible steps.
- Secrets belong in a vault, never in code, prompts, or pipeline logs.
- Generated infrastructure can open network access wider than intended; review every rule.

## Tips

- Keep pipelines fast; slow CI gets bypassed, and bypassed CI protects nothing.
- Write runbooks during calm weeks; incidents are bad authors.
- Tag and record exactly what was deployed, every time.

---

[Back to the capabilities index](README.md)

Page checked 2026-12-29. Unofficial community reference; availability varies by plan and region, anything unconfirmed is NOT VERIFIED, and official documentation wins where it conflicts with this page.
