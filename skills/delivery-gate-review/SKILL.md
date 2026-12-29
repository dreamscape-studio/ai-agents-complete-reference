---
name: delivery-gate-review
description: Review any delivery (code, document, design) through evidence gates before accepting it. Use when accepting work from an agent, a contractor, or your own earlier draft.
license: MIT
---

# Delivery Gate Review

## When to use
Before accepting, merging, publishing, or paying for any deliverable.

## Steps
1. **Freeze the claim.** Write exactly what the delivery claims to do, in testable sentences.
2. **Demand evidence, not description.** Tests run with commands and results, screenshots at real size, files with sizes/hashes. A summary is not evidence.
3. **Separate states.** Passed / Failed / Not run / Not tested — listed separately, never merged into "done".
4. **Independent review.** The reviewer must not be the author. The reviewer runs the tests or inspects the artifact personally; reading alone is not review.
5. **Numbered fixes.** Every defect gets a number, the problem, why it matters, and the correct pattern. Recheck after fixing.
6. **Gate, don't weaken.** A red gate blocks release, never the artifact. Never weaken a check to pass it.
7. **Close on evidence.** Accept only when evidence matches the claim; record what remains NOT TESTED.

## Red flags
- "Works on my side" without a command and output.
- Screenshots cropped to hide problems.
- Numbers without denominators or sources.
- Silent no-ops presented as success.
