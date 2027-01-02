# OpenHands — capabilities

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2027-01-02. Not affiliated with OpenHands or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Documented capabilities

| Autonomous coding agent: edits files, runs shell commands and tests inside a sandboxed workspace | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Issue-to-pull-request flow: label an issue and review the resulting pull request | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Agent Canvas: self-hosted workspace to start conversations and manage automations | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Bring your own model: hosted providers or local models through LiteLLM-compatible routes | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| OpenHands Cloud: hosted sandboxes with GitHub, GitLab, Bitbucket and Slack integrations | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Software Agent SDK: build and embed your own agents on the same engine (MIT) | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Scheduled and event-driven automations for recurring engineering tasks | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Microagents and repository instructions to steer behaviour per project | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Teams/Enterprise: roles, SSO, budgets and service accounts on your infrastructure | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| REST API and webhooks for integrating agent runs into your own tooling | State the goal, the deadline, the approval limit, and what evidence proves it is done |

## How to delegate well

1. **Goal in one sentence.** Name the outcome, not the steps.
2. **Constraints.** Date window, budget ceiling, what must never happen without your yes.
3. **Evidence.** Say what proof closes the task: a file, a log, a confirmation.
4. **Review.** Check names, dates and numbers against your own records.

## Honest limits

- Approval caution: the agent runs code and shell commands in its sandbox — review diffs and test results before merging, and never give it production credentials
- Free software, paid inference: model calls are billed to your own provider keys, and long autonomous runs can consume large token budgets
- Self-hosting means you own updates, backups, sandbox isolation and key storage; the open tier has no managed safety net
- Licence scope: MIT covers the main repository and SDK; enterprise components carry separate terms — check each repository before redistributing
- Cloud conversation limits and exact session caps are NOT VERIFIED here; confirm on the official pricing page before relying on them
