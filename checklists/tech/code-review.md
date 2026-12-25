# Code Review Checklist

**When to use:** When reviewing a colleague's change before merge.

## Understand first

- [ ] Read the linked issue and the change description before the diff
- [ ] Check the change solves the stated problem and nothing extra
- [ ] Run the code or tests locally for anything non-trivial
- [ ] Note questions separately from blocking objections

## Review the code

- [ ] Look for correctness, edge cases and error handling first
- [ ] Check security: input validation, authorisation and secrets
- [ ] Assess readability, naming and whether tests would catch regressions
- [ ] Confirm logging helps debugging without leaking personal data

## Respond well

- [ ] Be specific, kind and suggest alternatives with reasons
- [ ] Approve, request changes or comment, do not leave ambiguity
- [ ] Re-review promptly after fixes
- [ ] Thank the author for anything done particularly well

## Common pitfalls

- Approving from the diff title without running anything
- Style nitpicks blocking an urgent fix
- Vague comments like 'this is wrong' with no explanation

## Sign-off

Completed by: ____________________  Date: ____________________  Next review: ____________________
