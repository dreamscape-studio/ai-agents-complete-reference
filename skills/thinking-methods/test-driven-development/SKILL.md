---
name: test-driven-development
description: Write the failing test first, make it pass with the smallest change, then refactor under green tests — one vertical slice at a time.
license: MIT
---

# Test-Driven Development

Original wording of a well-known method; no third-party text copied.

## When to use
- New behavior, bug fixes, and any code whose correctness matters beyond today.
- When you catch yourself writing implementation before knowing how you will prove it works.
- Not for: throwaway prototypes whose only job is answering a question, or pure visual exploration.

## Steps
1. **Pick one behavior.** The smallest observable slice: given this, when that, then the result.
2. **Write the test, watch it fail.** Red for the right reason — the behavior is missing, not a typo or broken harness.
3. **Smallest change to green.** No extra features, no speculative generality. Ugly is allowed; wrong is not.
4. **Refactor under green.** Clean names and structure while tests keep passing; if a refactor breaks a test, the test just paid for itself.
5. **Repeat slice by slice.** Each cycle leaves the system working and better specified than before.

## Output
Working slice with its test written first, red-then-green evidence, refactor done under green, next slice named.

## Limits
- Tests prove the behavior you specified, not the behavior users need; pair with design and acceptance criteria.
- A test that never failed proves nothing; always watch red first.
