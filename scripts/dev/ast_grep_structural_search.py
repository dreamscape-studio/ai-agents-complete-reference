#!/usr/bin/env python3
"""Structural code search via ast-grep (MIT), if it is installed.

Thin, offline wrapper around the external `ast-grep` CLI
(https://github.com/ast-grep/ast-grep, MIT). This script copies no
upstream code; it only locates the binary and forwards a pattern search,
so agents get syntax-aware matches instead of noisy text grep.

Usage:
    python3 scripts/dev/ast_grep_structural_search.py 'print($X)' python [paths...]

Exit codes: ast-grep's own code on success; 2 with install guidance
when ast-grep is not on PATH (pip install ast-grep-cli, or see the
project README for other installers). Trialled 2026-12-26 with
ast-grep-cli 0.51.4 in an isolated environment.
"""
import shutil
import subprocess
import sys


def main(argv):
    if len(argv) < 3:
        print(__doc__)
        return 2
    binary = shutil.which("ast-grep")  # not "sg": that name is setgroups on Linux
    if not binary:
        print("ast-grep is not installed. Install it with "
              "`pip install ast-grep-cli` (MIT, "
              "https://github.com/ast-grep/ast-grep), then retry.",
              file=sys.stderr)
        return 2
    pattern, language, paths = argv[1], argv[2], argv[3:] or ["."]
    cmd = [binary, "run", "-p", pattern, "-l", language, *paths]
    return subprocess.call(cmd)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
