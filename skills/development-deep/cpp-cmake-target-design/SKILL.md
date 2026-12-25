---
name: cpp-cmake-target-design
description: "Use when: CMake build is a tangle of global flags and include paths."
license: MIT
---

# C++ Cmake Target Design

Category: languages

## When to use

CMake build is a tangle of global flags and include paths. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Targets
- Dependencies
- Platforms supported

## Steps

1. Define targets with target_include_directories and target_link_libraries only.
2. Use PRIVATE/PUBLIC/INTERFACE visibility deliberately.
3. Fetch dependencies via FetchContent or vcpkg manifest mode.
4. Set CMAKE_CXX_STANDARD per target with compile features.
5. Enable warnings as errors only for own code, not dependencies.
6. Test install tree with cmake --install and a downstream consumer.

## Outputs

- Modern target-based CMake consumable downstream.

## Limits and pitfalls

- Globbing sources breaks rebuild detection; list files explicitly.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
