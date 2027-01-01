# Big-AGI — capabilities

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2027-01-01. Not affiliated with Big-AGI or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Documented capabilities

| Multi-model chat: switch providers and models mid-conversation without losing context | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Beam: run several models in parallel on one prompt, compare answers, and merge them | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Bring-your-own-keys for 20+ hosted providers, plus any OpenAI-compatible endpoint | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Local model servers: Ollama, LocalAI and LM Studio alongside cloud models | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Personas: reusable system-prompt roles, including a persona creator | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| AI Inspector: inspect requests and responses for debugging and cost awareness | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Image generation and editing, attachments, diagrams and multi-modal input (model-dependent) | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Web search with citations for supported models, plus voice modes (provider-dependent) | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Local-first storage, chat search, export/import, and folders for organising work | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Self-host with Docker or Vercel, or use hosted big-agi.com with optional Pro sync | State the goal, the deadline, the approval limit, and what evidence proves it is done |

## How to delegate well

1. **Goal in one sentence.** Name the outcome, not the steps.
2. **Constraints.** Date window, budget ceiling, what must never happen without your yes.
3. **Evidence.** Say what proof closes the task: a file, a log, a confirmation.
4. **Review.** Check names, dates and numbers against your own records.

## Honest limits

- Approval caution: before self-hosting for a team, update to v2.2.0 or later and rotate any server-side vendor keys used on versions before 2.1.2, per the project's own security advisory GHSA-ch4v-7g48-395f
- Free software, paid inference: every hosted model call is billed to your own provider keys, and Beam multiplies that cost by the number of models compared
- Self-hosting means you own updates, backups, access control and key storage; there is no managed safety net on the open tier
- Hosted sync and storage are Pro features; the free hosted tier is local to one browser/device (exact free-tier limits NOT VERIFIED)
- Feature depth varies sharply by provider and model; search, voice, image and reasoning support must be checked per model, not assumed
