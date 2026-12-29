# Khoj — capabilities

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-26. Not affiliated with Khoj or
> its maker. Where this page and official sources conflict, the official
> source wins. Items marked NOT VERIFIED could not be confirmed from
> official/public sources on the check date.

## Documented capabilities

Vendor documentation is a claim, not independent proof of reliability. Each
capability below was documented by official/public sources checked on
2026-12-26; test on low-stakes tasks before trusting it with money, accounts
or deadlines.

| Capability (documented) | How to delegate it well |
|---|---|
| Semantic search and cited answers over your own documents (Markdown, org-mode, PDF, Word, Notion, GitHub) | Verify with one low-stakes real task and compare against your own records |
| Web search answers mixed with private document retrieval | Check the approval gate before anything sends, spends or deletes |
| Any online or local LLM: GPT, Claude, Gemini, DeepSeek, Kimi or local models such as via Ollama | Test export and deletion before depending on this |
| Custom agents with their own prompts and tools | Confirm current limits on the official page; pricing and caps change quietly |
| Scheduled automations and deep research runs | Keep secrets and other people's private data out of the first test |
| Clients for browser, Obsidian, Emacs, desktop and phone; WhatsApp client reported (current status NOT VERIFIED) | Measure time and corrections, not just whether it answered |
| Code execution, image generation and voice features documented in the project | Re-check after updates; documented behaviour can drift |
| Self-hosting with Docker Compose or pip install khoj | Name the evidence that proves it worked before you start |
| Scales from on-device personal use to multi-user deployment | Try the failure case once: missing input, wrong name, tight deadline |

## Delegation pattern that works for Khoj

1. **Goal in one sentence.** Name the outcome, not the steps.
2. **Constraints.** Date/time window, budget ceiling, who may be contacted,
   and what must never happen without your approval.
3. **Evidence of done.** Ask for the link, file, screenshot or summary you
   can check in under a minute.
4. **Approval gate.** Anything that spends money, sends in your name, or
   changes an account waits for your explicit yes.
5. **Fallback.** Say what to do if the first option fails: stop and report,
   or try the named alternative.

## What to verify yourself

- Maintenance mode: only bug fixes and targeted high-value features; successor project is Pipali
- Khoj Cloud is shut down; self-hosting means you run, secure, back up and upgrade the server
- AGPL-3.0 copyleft: network-facing modified deployments must offer source; unsuitable for closed embedding without advice
- Telemetry on by default reported by third-party scans; check and disable if unwanted (NOT VERIFIED in current release)
- Answer quality depends on your indexing, chunking and chosen model
