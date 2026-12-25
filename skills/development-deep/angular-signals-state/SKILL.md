---
name: angular-signals-state
description: "Use when: Angular signals adoption for fine-grained reactivity."
license: MIT
---

# Angular Signals State

Category: frontend

## When to use

Angular signals adoption for fine-grained reactivity. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Angular version
- State locations
- Rxjs interop

## Steps

1. Signal for synchronous state, computed for derivations.
2. Effects only for DOM/logging side effects.
3. toSignal/toObservable bridges at RxJS boundaries.
4. Input signals and model inputs for components.
5. OnPush change detection pairing with signals.
6. Test signal logic without TestBed where pure.

## Outputs

- Signal-based Angular state management.

## Limits and pitfalls

- Signals and RxJS mixing needs clear conventions.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
