---
name: python-packaging-pyproject
description: "Use when: Publishing a Python package with broken metadata or missing data files."
license: MIT
---

# Python Packaging Pyproject

Category: languages

## When to use

Publishing a Python package with broken metadata or missing data files. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Pyproject.toml
- Package layout
- Target index

## Steps

1. Choose hatchling or setuptools backend and pin build requirements.
2. Use src layout so tests import the installed package, not the repo folder.
3. Declare package-data and entry points explicitly, then build wheel and sdist with python -m build.
4. Inspect wheel contents with unzip -l before uploading anything.
5. Test install in a clean venv and run the console script from another directory.
6. Publish to TestPyPI first and verify metadata rendering and classifiers.

## Outputs

- Reproducible wheel/sdist verified in a clean environment.

## Limits and pitfalls

- Version must be bumped per upload; PyPI rejects reused filenames forever.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
