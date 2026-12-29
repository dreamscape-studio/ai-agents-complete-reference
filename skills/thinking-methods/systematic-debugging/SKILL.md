---
name: systematic-debugging
description: "No random edits: reproduce the failure, shrink it to the smallest case, form one hypothesis at a time, fix the root cause, and prove it with a test."
license: MIT
---

# Systematic Debugging

Original wording of a well-known method; no third-party text copied.

## When to use
- Any bug whose cause is not already proven, especially intermittent or 'works on my machine' ones.
- When two attempted fixes have failed — the third guess is the expensive one.
- Not for: a typo you can see and verify in one step; fix and verify directly.

## Steps
1. **Reproduce reliably.** Exact steps, environment, and the observed vs expected result. No reproduction, no fix — only theories.
2. **Shrink the case.** Remove everything not needed to trigger it; the smallest failing case points at the cause.
3. **One hypothesis at a time.** State it, predict what evidence would confirm or kill it, then check. Log dead ends so they are not retried.
4. **Fix the root, not the symptom.** The change should explain why the bug happened and why it cannot recur the same way.
5. **Prove and protect.** The reproduction now passes; add a regression test; run the surrounding suite.

## Output
Debug record: reproduction steps, smallest case, hypotheses tried with verdicts, root cause, fix, regression test result.

## Limits
- If you cannot reproduce it, say so and instrument instead of guessing; an unproven fix is a new bug with confidence.
- Timebox: if hypotheses keep dying, widen the evidence (logs, bisect, fresh eyes) rather than editing harder.
