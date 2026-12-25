---
name: macroquad-rust-game-development
description: "Use when: building with Macroquad Rust Game Development, using immediate drawing, input, audio, and WASM builds."
license: MIT
---

# Macroquad Rust Game Development

Category: languages-frameworks

## When to use

Building with Macroquad Rust Game Development, using immediate drawing, input, audio, and WASM builds.

## Inputs

Game or app concept, target platforms, asset list with licenses, and performance targets.

## Steps

1. Set up the project in Macroquad Rust Game Development with version control and ignore rules for generated files from the start.
2. Prototype the core interaction with placeholder assets using immediate drawing, input, audio, and WASM builds before producing final art.
3. Structure scenes, entities, or modules so gameplay logic is testable outside the render loop.
4. Profile frame time on the weakest target device early; fix the biggest cost first.
5. Add save, settings, and pause handling before content grows around their absence.
6. Build for every target platform regularly and test the exported build, not only the editor.

## Outputs

A playable build on target platforms with profiled performance and version-controlled source.

## Limits and pitfalls

Editor performance lies: test exported builds on real hardware, keep asset licenses recorded, and avoid scope that needs content you cannot produce.
