# OpenAI dots — prompts

[All agents](../README.md) | [Repository home](../../README.md)

[Overview](README.md) | [Capabilities](capabilities.md) | [Channels and integrations](channels-and-integrations.md) | [Pricing and limits](pricing-and-limits.md) | [Getting started](getting-started.md) | **Prompts** | [Templates](templates.md) | [Checklists](checklists.md) | [Safety and privacy](safety-and-privacy.md) | [Sources](sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with OpenAI. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. OpenAI writes the product name in lowercase: dots; one agent is a dot.


Original ready-to-copy prompts. Replace bracketed parts. Each prompt states
the outcome, sources, approval line, and evidence to return — the four things
that make delegation to an always-on agent safe. Forty more scenario prompts:
[prompts/README.md](prompts/README.md).

## Set the standing rules first

```text
Before we start: draft freely, but ask me before sending anything, spending
money, deleting anything, or sharing my information with a new recipient.
Use only the apps I connect. When you finish a task, show me what changed,
what evidence you used, and what still needs my decision.
```

## Morning calendar review

```text
Every weekday at [time], review my calendar for today and tomorrow. Flag
conflicts, missing preparation, and meetings with no agenda. Do not message
anyone. Return a short brief with links to the events you checked.
```

## Watch one source, draft only

```text
Watch [source/app] for [signal]. When it appears, prepare a draft response
using [template/standard] and bring it to me for approval. Do not send it.
If nothing changes for [period], stay quiet.
```

## Price-match watch

```text
I bought [item] from [store] on [date] for [price]. Watch for a price drop
within the store's price-match window, check the policy, and if a refund of
the difference looks available, show me the policy text and draft request
before contacting the store.
```

## Feedback into fixes

```text
Review [feedback source] weekly for recurring requests and bug reports.
Scope the smallest fixes, prepare tested changes for my review with evidence
of what you ran, and list anything you deliberately did not touch. Do not
merge or publish without my approval.
```

## Evidence update

```text
Keep [analysis/report] current as new data arrives in [source]. Rerun the
analysis, update figures, flag any conclusion that changed and why, and bring
me a diff-style summary before replacing the shared version.
```

## Follow-up tracker

```text
Track commitments I make in [email/meeting notes]. When a deadline approaches
or a thread goes quiet for [days], draft the follow-up and ask me before
sending. Keep a list of open commitments with owners and dates.
```

## Stop and report

```text
Pause work on [project]. Report what is done, what is running in Activity or
Scheduled, what separate Work/Codex tasks exist, and what would continue if I
pause you. Do not start anything new until I reply.
```
