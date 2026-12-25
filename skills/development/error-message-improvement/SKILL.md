---
name: error-message-improvement
description: "Use when: Users and developers cannot act on current error messages."
license: MIT
---

# Error Message Improvement

## When to use

Users and developers cannot act on current error messages.

## Inputs

Error catalog; support tickets; log samples.

## Steps

1. Collect most frequent/confusing messages from support and logs
2. Rewrite: what happened, likely cause, next action
3. Add stable error codes for searchability and support
4. Separate user copy from developer detail in same error object
5. Test messages against real failure scenarios

## Output

Actionable error catalog with codes.

## Quality checks

- Top messages rewritten
- codes stable
- no internals leaked to users

## Limits

Do not expose stack traces, SQL, or paths to end users.
