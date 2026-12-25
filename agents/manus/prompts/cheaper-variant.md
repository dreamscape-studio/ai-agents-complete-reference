# Prompt: Propose a cheaper variant

> Unofficial community reference. Manus capabilities named here are documented claims checked 2026-12-25 (see [sources](../sources.md)); anything unconfirmed is marked NOT VERIFIED. Credit costs vary by task and no fixed per-task price is assumed.

## Purpose

Use this prompt when you need informed cost trade-offs. It is written for Manus's
strengths - long multi-step work in a cloud sandbox, parallel research and
finished artefacts - and against its known weakness: credit cost that is hard
to predict in advance, so the ceiling and the evidence request are built in.

## Copy-ready prompt

```text
Propose a version of [task] that costs roughly half the credits: what scope, depth or polish would be lost, and what would remain decision-grade? Do not start either version yet.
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

The result is informed cost trade-offs, inside the stated ceiling and boundaries, with evidence you can inspect. Record credits used beside the deliverable so
the next use of this prompt starts from a measured cost.

## Related

- [Manus overview](../README.md)
- [More Manus prompts](README.md)
- [Capabilities](../capabilities.md)
