---
name: angular-rxjs-subscription-leaks
description: "Use when: Angular subscriptions leak and duplicate HTTP calls."
license: MIT
---

# Angular Rxjs Subscription Leaks

Category: frontend

## When to use

Angular subscriptions leak and duplicate HTTP calls. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Observable sources
- Component lifecycle
- Async pipe usage

## Steps

1. Prefer async pipe in templates over manual subscribe.
2. Use takeUntilDestroyed for imperative subscriptions.
3. Share HTTP observables with shareReplay where caching intended.
4. SwitchMap for search inputs to cancel stale requests.
5. Audit Subjects never completing on destroy.
6. Test with marble diagrams for complex operator chains.

## Outputs

- Leak-free RxJS with cancellation semantics.

## Limits and pitfalls

- shareReplay without refCount keeps sources alive forever.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
