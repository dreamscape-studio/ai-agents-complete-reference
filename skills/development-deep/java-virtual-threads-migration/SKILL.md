---
name: java-virtual-threads-migration
description: "Use when: Java service thread pools saturate on blocking I/O."
license: MIT
---

# Java Virtual Threads Migration

Category: languages

## When to use

Java service thread pools saturate on blocking I/O. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Jdk version
- Executor usage
- Synchronized blocks

## Steps

1. Upgrade to JDK 21+ and use Executors.newVirtualThreadPerTaskExecutor.
2. Replace synchronized blocks holding during I/O with ReentrantLock to avoid pinning.
3. Remove thread-pool sizing tuned for platform threads; bound with Semaphore instead.
4. Check ThreadLocal usage; virtual threads make heavy ThreadLocals costly.
5. Load test with JFR recording to find pinned threads.
6. Verify JDBC drivers and libraries do not pin carriers.

## Outputs

- Virtual-thread executor with pinning eliminated.

## Limits and pitfalls

- CPU-bound work gains nothing; virtual threads help blocking I/O only.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
