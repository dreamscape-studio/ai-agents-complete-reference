---
name: python-asyncio-task-cancellation
description: "Use when: Cancelling asyncio tasks leaves dangling coroutines or swallowed CancelledError."
license: MIT
---

# Python Asyncio Task Cancellation

Category: languages

## When to use

Cancelling asyncio tasks leaves dangling coroutines or swallowed CancelledError. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Event loop code
- Task creation sites
- Shutdown path

## Steps

1. Inventory create_task calls and assign owners that await or cancel each task.
2. Wrap long waits in asyncio.timeout and distinguish timeout from external cancellation.
3. On shutdown cancel task groups, then gather with return_exceptions to drain cleanup.
4. Never suppress CancelledError without re-raising after finally-block cleanup.
5. Replace loop.run_until_complete hacks with asyncio.Runner for deterministic closing.
6. Test cancellation mid-await with pytest-asyncio and assert resources were released.

## Outputs

- Cancellation-safe async code with drained tasks and passing tests.

## Limits and pitfalls

- Blocking calls inside coroutines still stall the loop; move them to threads or processes.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
