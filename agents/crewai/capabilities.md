# CrewAI — capabilities

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2027-01-02. Not affiliated with CrewAI or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Documented capabilities

| Crews: role-based agent teams with goals, backstories and delegated tasks | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Flows: event-driven workflows with explicit control flow around crews | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Tools and integrations: built-in and custom tools, including MCP client support | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Memory: short-term, long-term and entity memory across runs | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Knowledge sources: files and documents grounded into agent context | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Human-in-the-loop input and guardrails on task outputs | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Model choice: hosted providers or local models through LiteLLM-compatible routes | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| CrewAI AMP Studio: visual builder, tracing and deployment for crews and flows | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| AMP governance: SSO, RBAC, PII redaction and policies on Enterprise | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Export as MCP server from the AMP platform | State the goal, the deadline, the approval limit, and what evidence proves it is done |

## How to delegate well

1. **Goal in one sentence.** Name the outcome, not the steps.
2. **Constraints.** Date window, budget ceiling, what must never happen without your yes.
3. **Evidence.** Say what proof closes the task: a file, a log, a confirmation.
4. **Review.** Check names, dates and numbers against your own records.

## Honest limits

- Approval caution: crews can call tools and APIs autonomously — gate anything that sends, pays or deletes behind human-in-the-loop approval
- It is a developer framework: you write and maintain Python code; there is no consumer assistant app
- AMP pricing cliff: Basic stops at 50 executions/month and the next step is a custom Enterprise contract, with no published mid-tier
- Anonymous usage telemetry is collected by default in the framework; review and disable it if your policy requires
- Python version window: 3.10 or newer and below 3.14, so very new Python releases may not work yet (checked 2027-01-02)
