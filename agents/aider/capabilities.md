# Aider — capabilities

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-28. Not affiliated with Aider or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Documented capabilities

| Capability | Verify |
|---|---|
| Edit files in a local Git repository through a terminal chat session | Verify with one low-stakes real task and compare against your own records |
| Build a repository map that supplies codebase structure as model context | Check the approval gate before anything sends, spends or deletes |
| Connect to many hosted LLM providers, including Anthropic, OpenAI, Gemini, DeepSeek, and OpenRouter | Test export and deletion before depending on this |
| Use local models through routes such as Ollama and LM Studio | Confirm current limits on the official page; pricing and caps change quietly |
| Automatically commit accepted changes to Git with generated commit messages | Keep secrets and other people's private data out of the first test |
| Run configured linters and tests after edits and attempt fixes from their output | Measure time and corrections, not just whether it answered |
| Work across more than 100 programming and markup languages | Re-check after updates; documented behaviour can drift |
| Use code, architect, ask, and help chat modes for different kinds of interaction | Name the evidence that proves it worked before you start |
| Add images and web pages to a chat as visual or reference context | Try the failure case once: missing input, wrong name, tight deadline |
| Watch for AI comments in an editor, accept voice requests, and support scripted command-line or Python use | Save the output where you will find it again, dated |

## How to delegate well

1. **Goal in one sentence.** Name the outcome, not the steps.
2. **Constraints.** Date window, budget ceiling, what must never happen without your yes.
3. **Evidence.** Say what proof closes the task: a file, a log, a confirmation.
4. **Review.** Check names, dates and numbers against your own records.

## Honest limits

- A capable model is still required: hosted APIs need an account and key, while local models need suitable hardware and context settings
- Hosted-model token costs vary with repository context, added files, chat history, and model choice, so monthly spend is not fixed
- Edit quality depends heavily on the selected model and can produce incorrect or incomplete changes that require review and testing
- The primary experience is terminal- and Git-centred rather than a full graphical IDE, despite editor-watching and browser options
- Official homepage model examples checked on 2026-12-28 still highlighted older model generations, so built-in aliases and examples may lag the newest releases; the pace of future releases is NOT VERIFIED
