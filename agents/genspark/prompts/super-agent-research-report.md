# Prompt: Super Agent Research Report

> Unofficial community reference, checked 2026-12-25. Original writing under the repository MIT licence. Genspark capabilities below are documented claims, not independent proof; unconfirmed items are marked NOT VERIFIED. In-product pricing and limits win over this page.

## Purpose

A ready-to-copy Genspark prompt that produces an editable research report with a one-page executive summary while keeping credit spend and source quality under your control.

## Copy this prompt

```text
Create an editable research report with a one-page executive summary.

Context I am supplying: [the decision the report must support, date range, and sources you already trust].
Audience and deadline: [who reads this, and by when].
Credit guardrail: before generating, estimate the credit cost and tell me which parts use Free Quota-eligible modes versus credits. If the estimate exceeds [ceiling], propose a smaller version instead of starting.
Sources: attach a dated, openable source to every load-bearing claim. Separate facts I supplied, facts you retrieved, and your own inference. Mark anything you cannot verify as NOT VERIFIED rather than smoothing it over.
Approval gate: produce the deliverable and a short change summary, but do not send, publish, book, call or spend anything. Wait for my explicit approval.
Acceptance: every headline claim has a dated source; recommendations are separated from findings. End with a list of open questions and the credits this run used, if you can report them.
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

Long Super Agent jobs can burn credits quietly; ask for a checkpoint outline before the full run.

## Copy-ready prompt

```text
Help me with super agent research report.
Goal: [one sentence]
Facts only I know: [dates, names, constraints, budget or time limit]
Source material to stay faithful to: [paste or link]
Must wait for my explicit approval: spending, sending, deleting, sharing.
Return: the output itself, open questions named instead of guessed,
and the evidence that proves it is done.
```
