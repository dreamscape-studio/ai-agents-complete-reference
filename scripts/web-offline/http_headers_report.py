#!/usr/bin/env python3
# http_headers_report.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 http_headers_report.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Report saved HTTP response headers; sensitive values are redacted.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
import re

def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def read_input(args):
    if getattr(args, "input", None) and args.input != "-":
        return Path(args.input).read_text(encoding="utf-8-sig", errors="replace")
    return sys.stdin.read()

SENSITIVE = {"cookie", "set-cookie", "authorization", "proxy-authorization", "x-api-key"}
def transform(text, a):
    lines = text.splitlines()
    out, seen = [], {}
    if lines and lines[0].upper().startswith("HTTP/"):
        out.append("status_line: " + lines[0].strip())
        lines = lines[1:]
    for ln in lines:
        if not ln.strip():
            continue
        name, sep, value = ln.partition(":")
        if not sep:
            continue
        key = name.strip().lower()
        seen[key] = seen.get(key, 0) + 1
        shown = "(redacted)" if key in SENSITIVE else value.strip()
        out.append("%s: %s" % (name.strip(), shown))
    dupes = [k for k, c in seen.items() if c > 1]
    out.append("duplicate_headers: %s" % (", ".join(sorted(dupes)) or "none"))
    return "\n".join(out)

def main():
    p = argparse.ArgumentParser(description='Report saved HTTP response headers; sensitive values are redacted.')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, transform(read_input(a), a))

if __name__ == "__main__":
    main()
