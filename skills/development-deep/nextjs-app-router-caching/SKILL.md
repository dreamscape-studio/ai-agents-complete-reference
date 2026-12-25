---
name: nextjs-app-router-caching
description: "Use when: Next.js pages serve stale or uncached data unpredictably."
license: MIT
---

# Next.js App Router Caching

Category: frontend

## When to use

Next.js pages serve stale or uncached data unpredictably. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Route types
- Fetch usage
- Revalidation needs

## Steps

1. Classify routes static, dynamic or ISR per data freshness.
2. Set fetch cache and next.revalidate explicitly per call.
3. Use revalidatePath or revalidateTag after mutations.
4. Avoid cookies/headers in layouts forcing whole tree dynamic.
5. Inspect build output route table for static vs server marks.
6. Test cache behaviour in production build, not dev server.

## Outputs

- Predictable caching per route documented.

## Limits and pitfalls

- Dev mode caching differs; stale bugs appear only deployed.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
