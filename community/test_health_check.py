#!/usr/bin/env python3
"""Tests for community/health_check.py. Standard library only.

Builds a minimal repository fixture in a temporary directory and checks that
a complete fixture passes, and that a missing template, a broken internal
link, and CODEOWNERS without the owner each fail.

Run from the repository root:

    python3 community/test_health_check.py
"""

from __future__ import annotations

import contextlib
import importlib.util
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

_HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location(
    "health_check", _HERE / "health_check.py"
)
health_check = importlib.util.module_from_spec(_spec)
sys.modules[_spec.name] = health_check
_spec.loader.exec_module(health_check)


def write(root: Path, rel: str, text: str) -> None:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def build_fixture(root: Path) -> None:
    for rel in (
        "CONTRIBUTING.md",
        "CODE_OF_CONDUCT.md",
        "SUPPORT.md",
        "SECURITY.md",
        "LICENSE",
        "ATTRIBUTION.md",
    ):
        write(root, rel, f"# {rel}\n\nFixture content.\n")
    write(
        root,
        "community/README.md",
        "# Community guide\n\nSee [Contributing](../CONTRIBUTING.md) and "
        "[Reviewing](REVIEWING.md).\n",
    )
    for rel in (
        "community/CONTRIBUTOR-LADDER.md",
        "community/REVIEWING.md",
        "community/FIRST-TASKS.md",
    ):
        write(root, rel, "# Fixture\n\nEnglish fixture content.\n")
    write(root, "community/health_check.py", "# fixture\n")
    write(root, "community/test_health_check.py", "# fixture\n")
    write(root, ".github/CODEOWNERS", "* @dreamscape-studio\n/community/ @dreamscape-studio\n")
    write(root, ".github/pull_request_template.md", "## What this changes\n")
    write(root, ".github/ISSUE_TEMPLATE/config.yml", "blank_issues_enabled: false\n")
    for rel in ("bug-report.md", "correction.md", "suggestion.md"):
        write(root, f".github/ISSUE_TEMPLATE/{rel}", "---\nname: Fixture\n---\n")
    for rel in ("new-agent.yml", "new-skill.yml", "ui-translation.yml"):
        write(
            root,
            f".github/ISSUE_TEMPLATE/{rel}",
            "name: Fixture\ndescription: Fixture form\nbody:\n  - type: markdown\n",
        )
    for rel in ("q-a.yml", "ideas.yml", "show-and-tell.yml", "general.yml"):
        write(
            root,
            f".github/DISCUSSION_TEMPLATE/{rel}",
            "title: Fixture\nbody:\n  - type: markdown\n",
        )


class HealthCheckTests(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        build_fixture(self.root)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def failures(self) -> list[str]:
        return [r.name for r in health_check.run_checks(self.root) if not r.ok]

    def test_complete_fixture_passes(self) -> None:
        self.assertEqual(self.failures(), [])

    def test_missing_template_fails(self) -> None:
        (self.root / ".github/ISSUE_TEMPLATE/new-skill.yml").unlink()
        self.assertTrue(any("new-skill" in name for name in self.failures()))

    def test_broken_internal_link_fails(self) -> None:
        write(
            self.root,
            "community/README.md",
            "# Community guide\n\nSee [Missing](NO-SUCH-FILE.md).\n",
        )
        self.assertTrue(any("links resolve" in name for name in self.failures()))

    def test_codeowners_without_owner_fails(self) -> None:
        write(self.root, ".github/CODEOWNERS", "* @someone-else\n")
        self.assertTrue(any("codeowners" in name for name in self.failures()))

    def test_placeholder_marker_fails(self) -> None:
        write(self.root, "community/FIRST-TASKS.md", "# First tasks\n\nTODO: later\n")
        self.assertTrue(any("placeholders" in name for name in self.failures()))

    def test_main_exit_codes_and_json(self) -> None:
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = health_check.main(["--root", str(self.root), "--json"])
        self.assertEqual(code, 0)
        payload = json.loads(out.getvalue())
        self.assertEqual(payload["passed"], payload["total"])

        (self.root / ".github/DISCUSSION_TEMPLATE/ideas.yml").unlink()
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = health_check.main(["--root", str(self.root)])
        self.assertEqual(code, 1)
        self.assertIn("FAIL", out.getvalue())


if __name__ == "__main__":
    unittest.main(verbosity=2)
