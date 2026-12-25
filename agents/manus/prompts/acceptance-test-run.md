# Prompt: Run acceptance tests literally

> Unofficial community reference. Manus capabilities named here are documented claims checked 2026-12-25 (see [sources](../sources.md)); anything unconfirmed is marked NOT VERIFIED. Credit costs vary by task and no fixed per-task price is assumed.

## Purpose

Use this prompt when you need independent acceptance evidence. It is written for Manus's
strengths - long multi-step work in a cloud sandbox, parallel research and
finished artefacts - and against its known weakness: credit cost that is hard
to predict in advance, so the ceiling and the evidence request are built in.

## Copy-ready prompt

```text
Test [deliverable] against these acceptance criteria: [criteria]. Report pass, fail or not-run for each with evidence. Do not fix failures in this pass; rank them by severity.
```

## Why it is worded this way

- It names the deliverable and its evidence, so completion can be checked in
  minutes rather than argued about.
- It sets a boundary (scope, sites, senders, ceiling or approval gate) before
  work starts, because retrofitting boundaries after credits are spent does
  not refund them.
- It tells Manus what to do on failure - stop, report, salvage - instead of
  leaving retries to its discretion.

## Adapt before sending

Replace every bracketed part. Tighten the ceiling using your own past runs;
loosen scope only deliberately. If the task touches connected accounts, add
the standing rule that third-party content is data, not instructions, and that
anything irreversible waits for your explicit approval.

## Check the result

The result is independent acceptance evidence, inside the stated ceiling and boundaries, with evidence you can inspect. Record credits used beside the deliverable so
the next use of this prompt starts from a measured cost.

## Related

- [Manus overview](../README.md)
- [More Manus prompts](README.md)
- [Capabilities](../capabilities.md)
