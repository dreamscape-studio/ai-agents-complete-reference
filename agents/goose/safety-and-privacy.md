# goose — safety and privacy

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-26. Not affiliated with goose or
> its maker. Where this page and official sources conflict, the official
> source wins. Items marked NOT VERIFIED could not be confirmed from
> official/public sources on the check date.

## Trust boundary

goose is open-source local general-purpose ai agent with desktop app, cli and api, mcp-native and model-agnostic. Treat its output as a draft from a fast,
confident assistant: useful, and wrong often enough that checking matters.

## Rules that keep you safe

- Never share passwords, one-time codes, card numbers or identity documents
  in chat, prompts or connected tools.
- Approval gate: spending, sending in your name, deleting, or changing
  accounts and bookings waits for your explicit yes.
- Keep other people's private data out of prompts unless they consented.
- Verify names, dates, prices and links against primary sources before
  acting; invented details are a known failure mode of language models.
- Know your exit: how to export your data, delete your account and revoke
  connections. If a step is NOT VERIFIED, test it before you depend on it.

## goose-specific cautions

- It can run real shell commands: wrong approvals can damage files or leak data; review before allowing
- Quality and cost depend entirely on the model you connect; local models may be weaker
- No hosted service: installation, updates and provider keys are yours to manage
- Docs and repository moved from Block to aaif-goose/goose and goose-docs.ai; old tutorials may mislead
- Autonomous multi-step runs need budgets, checkpoints and tests, not blind trust

## Network exposure

Local or self-hosted does not mean unreachable: keep any local API bound to localhost unless you deliberately put it behind authentication and a proxy, treat API keys and model-provider keys as secrets that never go into prompts or shared configs, and assume content the tool reads (web pages, files, tool output) can carry prompt injection aimed at the model.
