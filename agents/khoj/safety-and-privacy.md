# Khoj — safety and privacy

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-26. Not affiliated with Khoj or
> its maker. Where this page and official sources conflict, the official
> source wins. Items marked NOT VERIFIED could not be confirmed from
> official/public sources on the check date.

## Trust boundary

Khoj is self-hosted open-source personal ai second brain over your documents and the web, with custom agents and scheduled automations. Treat its output as a draft from a fast,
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

## Khoj-specific cautions

- Maintenance mode: only bug fixes and targeted high-value features; successor project is Pipali
- Khoj Cloud is shut down; self-hosting means you run, secure, back up and upgrade the server
- AGPL-3.0 copyleft: network-facing modified deployments must offer source; unsuitable for closed embedding without advice
- Telemetry on by default reported by third-party scans; check and disable if unwanted (NOT VERIFIED in current release)
- Answer quality depends on your indexing, chunking and chosen model

## Network exposure

Local or self-hosted does not mean unreachable: keep any local API bound to localhost unless you deliberately put it behind authentication and a proxy, treat API keys and model-provider keys as secrets that never go into prompts or shared configs, and assume content the tool reads (web pages, files, tool output) can carry prompt injection aimed at the model.
