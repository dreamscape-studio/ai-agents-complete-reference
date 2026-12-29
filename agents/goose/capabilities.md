# goose — capabilities

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-26. Not affiliated with goose or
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
| Desktop app, CLI and API sharing one agent engine on macOS, Linux and Windows | Verify with one low-stakes real task and compare against your own records |
| Shell command execution, file editing and test running on your machine | Check the approval gate before anything sends, spends or deletes |
| MCP-native extensions: connect tools and data through Model Context Protocol servers | Test export and deletion before depending on this |
| Model-agnostic: many cloud providers or local models (provider count changes; exact count NOT VERIFIED) | Confirm current limits on the official page; pricing and caps change quietly |
| Recipes: reusable, shareable task definitions (documented by the project) | Keep secrets and other people's private data out of the first test |
| Sessions with conversation history and resumable work | Measure time and corrections, not just whether it answered |
| Coding, research, writing, data and automation tasks beyond code completion | Re-check after updates; documented behaviour can drift |
| Apache-2.0 open source, community-governed under the Agentic AI Foundation | Name the evidence that proves it worked before you start |
| Configuration through files and environment variables, including locale settings | Try the failure case once: missing input, wrong name, tight deadline |

## Delegation pattern that works for goose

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

- It can run real shell commands: wrong approvals can damage files or leak data; review before allowing
- Quality and cost depend entirely on the model you connect; local models may be weaker
- No hosted service: installation, updates and provider keys are yours to manage
- Docs and repository moved from Block to aaif-goose/goose and goose-docs.ai; old tutorials may mislead
- Autonomous multi-step runs need budgets, checkpoints and tests, not blind trust
