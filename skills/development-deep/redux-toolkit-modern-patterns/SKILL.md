---
name: redux-toolkit-modern-patterns
description: "Use when: Legacy Redux boilerplate modernisation."
license: MIT
---

# Redux Toolkit Modern Patterns

Category: frontend

## When to use

Legacy Redux boilerplate modernisation. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Store slices
- Async flows
- Rtk query adoption

## Steps

1. createSlice reducers with Immer mutable syntax.
2. RTK Query for server data replacing thunk fetch code.
3. Typed hooks useAppDispatch and useAppSelector.
4. Normalise entity state with createEntityAdapter.
5. Listener middleware for side effects over sagas where simpler.
6. Migrate slice by slice coexisting with legacy reducers.

## Outputs

- Modern Redux Toolkit store.

## Limits and pitfalls

- Redux still overkill for small apps; evaluate Zustand/Context.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
