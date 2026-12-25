#!/usr/bin/env python3
"""Community health check for this repository.

Read-only and offline, standard library only. Verifies that the community
documents, GitHub issue and discussion templates, and CODEOWNERS are present,
non-empty, and consistent with each other:

- required root, community, and .github files exist and are non-empty;
- CODEOWNERS routes every listed path to the repository owners and has a
  catch-all rule;
- issue forms declare name, description, and body; discussion forms declare
  title and body; the issue template config is present;
- internal Markdown links in community/ resolve to real files;
- community documents are English only (no Arabic-block characters) and
  contain no unfinished placeholder markers;
- community documents start with a top-level heading.

Usage, from the repository root:

    python3 community/health_check.py [--root PATH] [--json]

Exit code 0 means every check passed, 1 means at least one failed.
It never writes files, never uses the network, and never reads secrets.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path

OWNER = "@dreamscape-studio"

REQUIRED_FILES = [
    "CONTRIBUTING.md",
    "CODE_OF_CONDUCT.md",
    "SUPPORT.md",
    "SECURITY.md",
    "LICENSE",
    "ATTRIBUTION.md",
    "community/README.md",
    "community/CONTRIBUTOR-LADDER.md",
    "community/REVIEWING.md",
    "community/FIRST-TASKS.md",
    "community/health_check.py",
    "community/test_health_check.py",
    ".github/CODEOWNERS",
    ".github/pull_request_template.md",
    ".github/ISSUE_TEMPLATE/config.yml",
    ".github/ISSUE_TEMPLATE/bug-report.md",
    ".github/ISSUE_TEMPLATE/correction.md",
    ".github/ISSUE_TEMPLATE/suggestion.md",
    ".github/ISSUE_TEMPLATE/new-agent.yml",
    ".github/ISSUE_TEMPLATE/new-skill.yml",
    ".github/ISSUE_TEMPLATE/ui-translation.yml",
    ".github/DISCUSSION_TEMPLATE/q-a.yml",
    ".github/DISCUSSION_TEMPLATE/ideas.yml",
    ".github/DISCUSSION_TEMPLATE/show-and-tell.yml",
    ".github/DISCUSSION_TEMPLATE/general.yml",
]

COMMUNITY_DOCS = [
    "community/README.md",
    "community/CONTRIBUTOR-LADDER.md",
    "community/REVIEWING.md",
    "community/FIRST-TASKS.md",
]

ISSUE_FORMS = [
    ".github/ISSUE_TEMPLATE/new-agent.yml",
    ".github/ISSUE_TEMPLATE/new-skill.yml",
    ".github/ISSUE_TEMPLATE/ui-translation.yml",
]

DISCUSSION_FORMS = [
    ".github/DISCUSSION_TEMPLATE/q-a.yml",
    ".github/DISCUSSION_TEMPLATE/ideas.yml",
    ".github/DISCUSSION_TEMPLATE/show-and-tell.yml",
    ".github/DISCUSSION_TEMPLATE/general.yml",
]

# Arabic, Arabic Supplement, and Arabic Extended-A blocks. Community content
# is English only; site interface translations live in site/i18n.js instead.
NON_ENGLISH_RE = re.compile(r"[\u0600-\u06ff\u0750-\u077f\u08a0-\u08ff]")
PLACEHOLDER_RE = re.compile(r"\b(TODO|TBD)\b|lorem ipsum", re.IGNORECASE)
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")


@dataclass
class CheckResult:
    name: str
    ok: bool
    detail: str = ""


def _read(root: Path, rel: str) -> str | None:
    path = root / rel
    if not path.is_file():
        return None
    return path.read_text(encoding="utf-8", errors="replace")


def check_required_files(root: Path) -> list[CheckResult]:
    results = []
    for rel in REQUIRED_FILES:
        path = root / rel
        if not path.is_file():
            results.append(CheckResult(f"exists: {rel}", False, "missing"))
        elif path.stat().st_size == 0:
            results.append(CheckResult(f"exists: {rel}", False, "empty file"))
        else:
            results.append(CheckResult(f"exists: {rel}", True))
    return results


def check_codeowners(root: Path) -> list[CheckResult]:
    text = _read(root, ".github/CODEOWNERS")
    if text is None:
        return [CheckResult("codeowners: owner routing", False, "file missing")]
    rules = [
        line.strip()
        for line in text.splitlines()
        if line.strip() and not line.strip().startswith("#")
    ]
    results = []
    results.append(
        CheckResult(
            "codeowners: has rules",
            bool(rules),
            "" if rules else "no non-comment rules",
        )
    )
    unowned = [rule for rule in rules if OWNER not in rule.split()]
    results.append(
        CheckResult(
            f"codeowners: every rule names {OWNER}",
            not unowned,
            "; ".join(unowned),
        )
    )
    has_catch_all = any(rule.split()[0] == "*" for rule in rules)
    results.append(
        CheckResult(
            "codeowners: catch-all rule",
            has_catch_all,
            "" if has_catch_all else "no '*' rule",
        )
    )
    return results


def check_forms(root: Path) -> list[CheckResult]:
    results = []
    for rel in ISSUE_FORMS:
        text = _read(root, rel)
        if text is None:
            results.append(CheckResult(f"issue form: {rel}", False, "missing"))
            continue
        missing = [key for key in ("name:", "description:", "body:") if key not in text]
        results.append(
            CheckResult(
                f"issue form: {rel}",
                not missing,
                "missing keys: " + ", ".join(missing) if missing else "",
            )
        )
    for rel in DISCUSSION_FORMS:
        text = _read(root, rel)
        if text is None:
            results.append(CheckResult(f"discussion form: {rel}", False, "missing"))
            continue
        missing = [key for key in ("title:", "body:") if key not in text]
        results.append(
            CheckResult(
                f"discussion form: {rel}",
                not missing,
                "missing keys: " + ", ".join(missing) if missing else "",
            )
        )
    config = _read(root, ".github/ISSUE_TEMPLATE/config.yml") or ""
    results.append(
        CheckResult(
            "issue template config: blank_issues_enabled set",
            "blank_issues_enabled" in config,
            "" if "blank_issues_enabled" in config else "key not found",
        )
    )
    return results


def check_community_docs(root: Path) -> list[CheckResult]:
    results = []
    for rel in COMMUNITY_DOCS:
        text = _read(root, rel)
        if text is None:
            results.append(CheckResult(f"doc: {rel}", False, "missing"))
            continue
        results.append(
            CheckResult(
                f"doc heading: {rel}",
                text.lstrip().startswith("# "),
                "" if text.lstrip().startswith("# ") else "no top-level heading",
            )
        )
        results.append(
            CheckResult(
                f"doc english only: {rel}",
                NON_ENGLISH_RE.search(text) is None,
                "non-English characters found"
                if NON_ENGLISH_RE.search(text)
                else "",
            )
        )
        results.append(
            CheckResult(
                f"doc no placeholders: {rel}",
                PLACEHOLDER_RE.search(text) is None,
                "placeholder marker found" if PLACEHOLDER_RE.search(text) else "",
            )
        )
        broken = []
        for target in LINK_RE.findall(text):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            clean = target.split("#", 1)[0]
            if not clean:
                continue
            if not (root / rel).parent.joinpath(clean).resolve().exists():
                broken.append(target)
        results.append(
            CheckResult(
                f"doc links resolve: {rel}",
                not broken,
                "broken: " + ", ".join(broken) if broken else "",
            )
        )
    return results


def run_checks(root: Path) -> list[CheckResult]:
    root = root.resolve()
    results: list[CheckResult] = []
    results.extend(check_required_files(root))
    results.extend(check_codeowners(root))
    results.extend(check_forms(root))
    results.extend(check_community_docs(root))
    return results


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="repository root (default: parent of the community folder)",
    )
    parser.add_argument("--json", action="store_true", help="print JSON results")
    args = parser.parse_args(argv)

    results = run_checks(args.root)
    passed = sum(1 for result in results if result.ok)

    if args.json:
        print(
            json.dumps(
                {
                    "root": str(args.root.resolve()),
                    "passed": passed,
                    "total": len(results),
                    "checks": [
                        {"name": r.name, "ok": r.ok, "detail": r.detail}
                        for r in results
                    ],
                },
                indent=2,
            )
        )
    else:
        for result in results:
            status = "PASS" if result.ok else "FAIL"
            line = f"{status}  {result.name}"
            if result.detail:
                line += f"  ({result.detail})"
            print(line)
        print(f"\n{passed}/{len(results)} checks passed")

    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
