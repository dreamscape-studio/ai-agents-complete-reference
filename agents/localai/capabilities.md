# LocalAI — capabilities

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-30. Not affiliated with LocalAI or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Documented capabilities

| Documented capability | Workflow pattern |
|---|---|
| Saved agents with tools, skills, files, Knowledge collections, Projects and triggers in the web UI | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| 80+ backends: text, vision, speech-to-text, text-to-speech and realtime speech, image, video, music, embeddings, reranking and object detection | Name the inputs only you know and remove secrets before starting |
| OpenAI- and Anthropic-compatible API formats, so existing clients and agents can point at your own server | Run a small first pass and read the result critically before widening scope |
| MCP client and server support for tool integration in both directions | Set the approval gate: spending, sending and deleting wait for your yes |
| Add-ons library: office documents, sandbox, tables, chat apps, mail and calendar | Save the output where you will find it again, dated, with measured numbers |
| Terminal agent that asks approval before state-changing actions | Test the failure path once: wrong input, missing access, stale data |
| Models from the built-in gallery, Hugging Face, the Ollama OCI registry and other OCI registries | Check names, dates and prices against primary sources |
| Runs on CPU or GPU across NVIDIA, AMD, Intel, Apple Silicon, Vulkan and Jetson hardware | Log corrections so the same mistake is not repeated |
| Docker, Docker Compose, Kubernetes/Helm, Podman and desktop app (macOS/Linux; Windows experimental) | Decide the review date and owner before relying on it daily |
| API-key authentication with roles and quotas, plus a distributed/P2P mode | Confirm export or exit path before deep dependence |

## How to delegate well

1. **Goal in one sentence.** Name the outcome, not the steps.
2. **Constraints.** Date window, budget ceiling, what must never happen without your yes.
3. **Evidence.** Say what proof closes the task: a file, a log, a confirmation.
4. **Review.** Check names, dates and numbers against your own records.

## Honest limits

- More an engine and platform than a turnkey consumer assistant: setup and model choice are on you
- Model licences vary and some bar commercial use; the MIT code licence does not cover weights
- Windows desktop is experimental, and team roles/quotas were in development builds per the README
- Heavy models still need suitable RAM or GPU despite CPU support
- Operator must enable authentication before exposing the service; a built-in agent that can read files and run commands must be treated as potentially destructive
