# Letta — capabilities

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-30. Not affiliated with Letta or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Documented capabilities

| Documented capability | Workflow pattern |
|---|---|
| Git-versioned memory filesystem (MemFS) with memory blocks and background dreaming/reflection that consolidates what the agent learned | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Persistent identity across conversations: one agent, many conversations, shared memory and message search | Name the inputs only you know and remove secrets before starting |
| Skills the agent can create or import, system-prompt learning, and mods that extend the harness | Run a small first pass and read the result critically before widening scope |
| Subagents for delegated work, plus schedules, crons and heartbeats for proactive runs | Set the approval gate: spending, sending and deleting wait for your yes |
| Messaging channels: Telegram, WhatsApp, Slack, Discord and Signal, plus custom channels on the local backend | Save the output where you will find it again, dated, with measured numbers |
| Model switching across API providers, coding plans, gateways and local inference (Ollama, LM Studio, llama.cpp, OpenAI-compatible endpoints) | Test the failure path once: wrong input, missing access, stale data |
| CLI install via npm (@letta-ai/letta-code, Node.js 22.19+) or uv/pipx, plus web, desktop and mobile access via chat.letta.com | Check names, dates and prices against primary sources |
| Headless and CI mode for unattended runs with the same memory | Log corrections so the same mistake is not repeated |
| Remote computers and cloud sandboxes for heavier work, billed per running hour | Decide the review date and owner before relying on it daily |
| TypeScript Agent SDK to embed stateful agents in your own applications | Confirm export or exit path before deep dependence |

## How to delegate well

1. **Goal in one sentence.** Name the outcome, not the steps.
2. **Constraints.** Date window, budget ceiling, what must never happen without your yes.
3. **Evidence.** Say what proof closes the task: a file, a log, a confirmation.
4. **Review.** Check names, dates and numbers against your own records.

## Honest limits

- Developer-first surface: no no-code builder, and the connector catalog is narrow (messaging plus GitHub mainly)
- Fast-moving product: MemGPT/V1-era tutorials are stale and AgentFile export/import was removed
- Free tier includes no model usage: bring your own API keys or buy credits
- Heavy use costs well beyond the Pro credit: vendor estimates put power users around $200+/month in usage
- Automatic client-side dreaming is disabled by default on native Windows
