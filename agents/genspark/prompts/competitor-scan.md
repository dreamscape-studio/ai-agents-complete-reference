# Prompt: Competitor Scan

> Unofficial community reference, checked 2026-12-25. Original writing under the repository MIT licence. Genspark capabilities below are documented claims, not independent proof; unconfirmed items are marked NOT VERIFIED. In-product pricing and limits win over this page.

## Purpose

A ready-to-copy Genspark prompt that produces a competitor scan table with positioning, pricing evidence and gaps while keeping credit spend and source quality under your control.

## Copy this prompt

```text
Create a competitor scan table with positioning, pricing evidence and gaps.

Context I am supplying: [named competitors, the segment you care about, and your own offer].
Audience and deadline: [who reads this, and by when].
Credit guardrail: before generating, estimate the credit cost and tell me which parts use Free Quota-eligible modes versus credits. If the estimate exceeds [ceiling], propose a smaller version instead of starting.
Sources: attach a dated, openable source to every load-bearing claim. Separate facts I supplied, facts you retrieved, and your own inference. Mark anything you cannot verify as NOT VERIFIED rather than smoothing it over.
Approval gate: produce the deliverable and a short change summary, but do not send, publish, book, call or spend anything. Wait for my explicit approval.
Acceptance: pricing rows carry a check date and source; opinion is separated from evidence. End with a list of open questions and the credits this run used, if you can report them.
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

Competitor pages are marketing; treat their claims as claims, including about themselves.

## Copy-ready prompt

```text
Help me with competitor scan.
Goal: [one sentence]
Facts only I know: [dates, names, constraints, budget or time limit]
Source material to stay faithful to: [paste or link]
Must wait for my explicit approval: spending, sending, deleting, sharing.
Return: the output itself, open questions named instead of guessed,
and the evidence that proves it is done.
```
