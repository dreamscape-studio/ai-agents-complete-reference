# Prompt: Secondbrain Memory Audit

> Unofficial community reference, checked 2026-12-25. Original writing under the repository MIT licence. Genspark capabilities below are documented claims, not independent proof; unconfirmed items are marked NOT VERIFIED. In-product pricing and limits win over this page.

## Purpose

A ready-to-copy Genspark prompt that produces an audit list of what SecondBrain remembers, with keep/correct/delete decisions while keeping credit spend and source quality under your control.

## Copy this prompt

```text
Create an audit list of what SecondBrain remembers, with keep/correct/delete decisions.

Context I am supplying: [connected sources feeding memory and topics that must never be stored].
Audience and deadline: [who reads this, and by when].
Credit guardrail: before generating, estimate the credit cost and tell me which parts use Free Quota-eligible modes versus credits. If the estimate exceeds [ceiling], propose a smaller version instead of starting.
Sources: attach a dated, openable source to every load-bearing claim. Separate facts I supplied, facts you retrieved, and your own inference. Mark anything you cannot verify as NOT VERIFIED rather than smoothing it over.
Approval gate: produce the deliverable and a short change summary, but do not send, publish, book, call or spend anything. Wait for my explicit approval.
Acceptance: stale facts are dated; sensitive items are listed for removal, not repeated. End with a list of open questions and the credits this run used, if you can report them.
```

## Variables to replace

| Variable | Guidance |
|---|---|
| Supplied context | Paste or attach the real material; do not describe it from memory |
| Credit ceiling | A number you would actually stop at, not an aspiration |
| Audience/deadline | Named reader and real date, so tone and depth can be judged |

## Follow-up prompt if the first pass is weak

```text
Revise only these points: [numbered fixes]. Keep everything else unchanged, re-check the sources behind any claim you touch, and tell me the additional credit cost before regenerating media or long sections.
```

## Watch out

Memory from email, meetings and files is only as current as its sources; audit before relying.

## Copy-ready prompt

```text
Help me with secondbrain memory audit.
Goal: [one sentence]
Facts only I know: [dates, names, constraints, budget or time limit]
Source material to stay faithful to: [paste or link]
Must wait for my explicit approval: spending, sending, deleting, sharing.
Return: the output itself, open questions named instead of guessed,
and the evidence that proves it is done.
```
