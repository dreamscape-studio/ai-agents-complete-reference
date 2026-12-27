# Open Interpreter — capabilities

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-27. Not affiliated with Open Interpreter or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Documented capabilities

| Reads project files, edits code, reviews changes and runs terminal commands from natural language | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Native OS-level sandboxing on macOS, Linux and Windows | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Sandbox mode separated from approval policy: read-only, workspace-write and full-access profiles | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Filesystem and network gating with explicit approval before escalating beyond the workspace | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Switch providers and models from the terminal UI with /model | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Built-in providers (OpenAI, Amazon Bedrock, Ollama, LM Studio) plus a catalog including Anthropic, OpenRouter, DeepSeek, Kimi, Qwen and Groq | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Custom OpenAI-compatible, Responses-compatible and Anthropic Messages-compatible providers | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Model-specific harnesses switchable with /harness, including Claude Code, Kimi CLI, Qwen Code and SWE-agent shapes | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Reuses AGENTS.md, shared .agents/skills, skills, MCP servers and hooks | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Session resume/fork, non-interactive exec, ACP editor integration and a built-in QA skill for testing interfaces | State the goal, the deadline, the approval limit, and what evidence proves it is done |

## How to delegate well

1. **Goal in one sentence.** Name the outcome, not the steps.
2. **Constraints.** Date window, budget ceiling, what must never happen without your yes.
3. **Evidence.** Say what proof closes the task: a file, a log, a confirmation.
4. **Review.** Check names, dates and numbers against your own records.

## Honest limits

- Code-execution safety is the central risk: sandboxing reduces but does not remove it, especially under full access or rubber-stamped approvals
- Prompt injection via repository instructions, web content, MCP tools or skills can steer the agent; least privilege and review remain necessary
- Quality depends heavily on the chosen model and harness; low-cost models are less reliable on ambiguous long-horizon work
- Product-line confusion: Rust terminal agent, desktop app, legacy Python project and dormant 01 device work are distinct
- Hosted-model requests are routed through Open Interpreter servers and logged up to 30 days per official docs; desktop control availability NOT VERIFIED
