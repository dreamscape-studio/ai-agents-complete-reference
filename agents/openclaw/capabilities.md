# OpenClaw — capabilities

[All agents](../README.md) | [Repository home](../../README.md)

[Overview](README.md) | **Capabilities** | [Channels and integrations](channels-and-integrations.md) | [Pricing and limits](pricing-and-limits.md) | [Getting started](getting-started.md) | [Prompts](prompts.md) | [Templates](templates.md) | [Checklists](checklists.md) | [Safety and privacy](safety-and-privacy.md) | [Sources](sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with OpenClaw or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Documented capabilities

Vendor documentation is a claim, not independent proof of reliability. Each capability below was documented by official/public sources checked on 2026-12-25; test on low-stakes tasks before trusting it with money, accounts or deadlines.

| Capability (documented) | How to delegate it well |
|---|---|
| Self-hosted Gateway service | State the goal, the deadline, the budget/approval limit, and what evidence proves it is done |
| Web Control UI/dashboard and terminal interface | State the goal, the deadline, the budget/approval limit, and what evidence proves it is done |
| Multiple agents or an agent team | State the goal, the deadline, the budget/approval limit, and what evidence proves it is done |
| Browser, command execution, web search, skills and plugins | State the goal, the deadline, the budget/approval limit, and what evidence proves it is done |
| Workspace files and memory | State the goal, the deadline, the budget/approval limit, and what evidence proves it is done |
| Scheduled/background operation through the Gateway | State the goal, the deadline, the budget/approval limit, and what evidence proves it is done |
| Pairing with iPhone/iPad | State the goal, the deadline, the budget/approval limit, and what evidence proves it is done |
| Model-provider sign-in, API keys, Claude Code/Codex CLI login reuse, or local models | State the goal, the deadline, the budget/approval limit, and what evidence proves it is done |
| Docker, Nix, npm and native installer paths | State the goal, the deadline, the budget/approval limit, and what evidence proves it is done |
| Health checks, doctor and triage tooling | State the goal, the deadline, the budget/approval limit, and what evidence proves it is done |

## Delegation pattern that works for OpenClaw

1. **Goal in one sentence.** Name the outcome, not the steps: for example, arrange self-hosting the Gateway on a home server.
2. **Constraints.** Date/time window, budget ceiling, who may be contacted, and what must never happen without your approval.
3. **Evidence of done.** Ask for the confirmation number, screenshot, link, or summary you can check in under a minute.
4. **Approval gate.** Anything that spends money, sends a message in your name, or changes a booking/account waits for your explicit yes.
5. **Fallback.** Say what to do if the first option fails: stop and report, or try the named alternative.

## Worked delegation examples (original)

- "Please handle self-hosting the Gateway on a home server. Constraints: [date window], budget up to [amount], ask me before paying or confirming. Send me the confirmation details when done; if nothing fits, report the two closest options instead of booking."
- "Prepare connecting Telegram and WhatsApp channels but do not execute the final step. Show me the exact message/booking/payment you intend to make, with totals, and wait for my approval."
- "Watch for changes related to auditing a third-party skill before installing it and only message me when something actually changes, with what changed and what you recommend."
- "Summarise what you did this week on running a local model with no API charges, what it cost, and what is still open. Flag anything you were unsure about instead of guessing."

## What to verify yourself

- You own installation, updates, configuration, backups and security hardening
- Broad host/account access means mistakes or compromise can affect files, credentials, messages and connected services
- Prompt injection through email, webpages and messages is a documented risk
- Third-party skills are executable supply-chain risk and have included malicious submissions per security reporting
- Exposing the Gateway beyond a trusted network without strong authentication is dangerous
- One Gateway/agent is not a strong security boundary between mutually untrusted users
- Rapid development can change commands, configuration and behaviour between releases
