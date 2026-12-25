---
name: go-race-detector-ci
description: "Use when: Data races in Go appear only under production load."
license: MIT
---

# Go Race Detector CI

Category: languages

## When to use

Data races in Go appear only under production load. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Concurrent code paths
- Ci runtime budget

## Steps

1. Run go test -race on packages with shared state in CI.
2. Fix races by ownership: channel handoff or mutex around invariant.
3. Audit maps accessed from multiple goroutines without sync.RWMutex.
4. Check loop variable capture in goroutines pre Go 1.22 semantics.
5. Reproduce with stress test count=100 under race detector.
6. Keep race builds out of production binaries due to overhead.

## Outputs

- Race-free test suite enforced in CI.

## Limits and pitfalls

- Race detector only finds races that actually execute during tests.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
