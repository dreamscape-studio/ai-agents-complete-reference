#!/usr/bin/env python3
# chmod_octal_explain.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 chmod_octal_explain.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Explain an octal permission mode such as 755 as rwxr-xr-x.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path


def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def run(a):
    try:
        value = int(a.mode, 8)
    except ValueError:
        raise SystemExit("error: mode must be octal digits, e.g. 755")
    if not 0 <= value <= 0o777:
        raise SystemExit("error: mode must be between 000 and 777")
    perms = "".join(ch if value & bit else "-" for bit, ch in
                    zip([0o400,0o200,0o100,0o040,0o020,0o010,0o004,0o002,0o001], "rwxrwxrwx"))
    return "%s = %s (owner %s, group %s, others %s)" % (
        a.mode.zfill(3), perms, perms[0:3], perms[3:6], perms[6:9])

def main():
    p = argparse.ArgumentParser(description='Explain an octal permission mode such as 755 as rwxr-xr-x.')
    p.add_argument("mode", help="Octal mode, e.g. 755 or 644")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
