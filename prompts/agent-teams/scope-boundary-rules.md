# Scope Boundary Rules

**Category:** Agent Teams

## Purpose

Write boundaries that hold under pressure.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Write scope boundary rules for [PROJECT]. In scope: [IN_SCOPE]. Out of scope: [OUT_OF_SCOPE]. Include how boundary questions are decided, examples of tempting scope creep and the correct response, who can change scope (only the owner), and how changes propagate to briefs, knowledge base, and team notification in one execution.

How to work:
1. Reserve accounts, publishing, spending, and approvals to the human owner.
2. Give every task one owner, exclusive scope, and a reviewer who is not the executor.
3. Require evidence for every claim and explicit NOT TESTED declarations.

Output format:
Boundary rules with creep examples and change propagation.

Quality checks before you finish:
- Passed, failed, and not-run states are reported separately, never merged into 'verified'.
- Numbers are measured this run with their source, not copied from summaries.
- Blockers name the exact obstacle, what was tried, and the smallest decision needed.

Constraints:
- No agent expands its own scope, touches the owner's accounts, or weakens a quality gate to pass it.
- If essential information is missing, ask for it or state your assumption explicitly instead of inventing facts.
```

## Variables

| Placeholder | What to put in it |
|---|---|
| `[PROJECT]` | the work |
| `[IN_SCOPE]` | allowed work |
| `[OUT_OF_SCOPE]` | forbidden or deferred work |

## Expected output

Boundary rules with creep examples and change propagation.

## Tips and variants

- Scope written where the work happens binds later decisions.
- Variant: shrink the team size in the prompt to see which roles merge safely when fewer agents are available.
