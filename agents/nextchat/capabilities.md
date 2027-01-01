# NextChat — capabilities

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2027-01-01. Not affiliated with NextChat or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Documented capabilities

| Multi-provider chat: OpenAI, Azure, Anthropic, Google Gemini, DeepSeek, Groq and more via API keys | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Self-deployed model compatibility, including LocalAI and RWKV-Runner style local servers | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Masks: create, share and debug reusable prompt templates with preset context | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Plugins for network search, calculator and other APIs, plus an awesome-prompts library | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Artifacts: preview, copy and share generated content and webpages in a separate window | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Optional MCP support (ENABLE_MCP) with an MCP market, gated by the access code on current main | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Markdown, LaTeX, Mermaid and code highlighting with streaming responses | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Responsive PWA with dark mode, compact desktop clients, and an iOS app | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Chat history stored locally in the browser, with optional WebDAV/Upstash synchronisation | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Access-code protection (CODE) and custom model lists via environment variables | State the goal, the deadline, the approval limit, and what evidence proves it is done |

## How to delegate well

1. **Goal in one sentence.** Name the outcome, not the steps.
2. **Constraints.** Date window, budget ceiling, what must never happen without your yes.
3. **Evidence.** Say what proof closes the task: a file, a log, a confirmation.
4. **Review.** Check names, dates and numbers against your own records.

## Honest limits

- DO NOT DEPLOY AS-IS: tagged release v2.16.1 (2025-07-29) does not contain the October 2026 fix for unauthenticated MCP server actions (issue #6757, PR #6889 merged 2026-10-20); deploy a current main build with CODE set, or keep MCP disabled, and get explicit approval before any public deployment
- Release cadence is a risk in itself: no tagged release since 2025-07-29 while main keeps changing, so pinning to a release and tracking main are both maintenance burdens
- Access control is a shared access code, not per-user accounts; anyone with the code can spend your API keys
- Your API keys sit in deployment environment variables; a leaked deployment or fork can expose provider billing
- Hosted SaaS and enterprise pricing are NOT VERIFIED from official text checked 2027-01-01; do not quote prices without checking
