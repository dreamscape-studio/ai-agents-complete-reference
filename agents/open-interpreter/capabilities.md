# Open Interpreter — capabilities

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-27. Not affiliated with Open Interpreter or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Documented capabilities

| Capability | Verify |
|---|---|
| Reads project files, edits code, reviews changes and runs terminal commands from natural language | Verify with one low-stakes real task and compare against your own records |
| Native OS-level sandboxing on macOS, Linux and Windows | Check the approval gate before anything sends, spends or deletes |
| Sandbox mode separated from approval policy: read-only, workspace-write and full-access profiles | Test export and deletion before depending on this |
| Filesystem and network gating with explicit approval before escalating beyond the workspace | Confirm current limits on the official page; pricing and caps change quietly |
| Switch providers and models from the terminal UI with /model | Keep secrets and other people's private data out of the first test |
| Built-in providers (OpenAI, Amazon Bedrock, Ollama, LM Studio) plus a catalog including Anthropic, OpenRouter, DeepSeek, Kimi, Qwen and Groq | Measure time and corrections, not just whether it answered |
| Custom OpenAI-compatible, Responses-compatible and Anthropic Messages-compatible providers | Re-check after updates; documented behaviour can drift |
| Model-specific harnesses switchable with /harness, including Claude Code, Kimi CLI, Qwen Code and SWE-agent shapes | Name the evidence that proves it worked before you start |
| Reuses AGENTS.md, shared .agents/skills, skills, MCP servers and hooks | Try the failure case once: missing input, wrong name, tight deadline |
| Session resume/fork, non-interactive exec, ACP editor integration and a built-in QA skill for testing interfaces | Save the output where you will find it again, dated |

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
- Former hosted-model service routed requests through Open Interpreter servers with logs kept up to 30 days (official privacy policy, past tense, updated 2026-12-29); desktop control availability NOT VERIFIED
