# Open Interpreter — channels and integrations

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-27. Not affiliated with Open Interpreter or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Where it lives

Open-source terminal coding/computer agent (Apache-2.0 Rust version), provider-agnostic and optimised for low-cost and open-weight models, plus a related desktop workstation app. Official links are in [sources.md](sources.md).

## Documented surface

- Reads project files, edits code, reviews changes and runs terminal commands from natural language
- Native OS-level sandboxing on macOS, Linux and Windows
- Sandbox mode separated from approval policy: read-only, workspace-write and full-access profiles
- Filesystem and network gating with explicit approval before escalating beyond the workspace
- Switch providers and models from the terminal UI with /model
- Built-in providers (OpenAI, Amazon Bedrock, Ollama, LM Studio) plus a catalog including Anthropic, OpenRouter, DeepSeek, Kimi, Qwen and Groq
- Custom OpenAI-compatible, Responses-compatible and Anthropic Messages-compatible providers
- Model-specific harnesses switchable with /harness, including Claude Code, Kimi CLI, Qwen Code and SWE-agent shapes
- Reuses AGENTS.md, shared .agents/skills, skills, MCP servers and hooks
- Session resume/fork, non-interactive exec, ACP editor integration and a built-in QA skill for testing interfaces

## Integration discipline

- Connect the least-privilege account first; widen only after a week of clean runs.
- Anything not listed above is NOT VERIFIED for Open Interpreter; confirm on official pages before relying on it.
- Keep an export of your data outside Open Interpreter so leaving stays possible.
