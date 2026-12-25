---
name: node-express-error-handling
description: "Use when: Express apps crash or hang on async errors."
license: MIT
---

# Node Express Error Handling

Category: languages

## When to use

Express apps crash or hang on async errors. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Express version
- Route handlers
- Error response format

## Steps

1. Wrap async handlers or upgrade to Express 5 automatic forwarding.
2. Centralise error middleware with four-argument signature last in chain.
3. Distinguish operational errors from programmer errors for alerting.
4. Return RFC 9457 problem+json with stable error codes.
5. Never send stack traces to clients in production.
6. Test error paths with supertest for 400, 404 and 500 shapes.

## Outputs

- Consistent error responses and no hung requests.

## Limits and pitfalls

- Headers already sent errors need stream-aware handling.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
