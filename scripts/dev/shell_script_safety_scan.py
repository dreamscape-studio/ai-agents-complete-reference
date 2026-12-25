#!/usr/bin/env python3
# shell_script_safety_scan.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 shell_script_safety_scan.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Scan a shell script for risky patterns (report only, never runs it).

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

CHECKS = [(r"\brm\s+-[a-z]*r", "recursive removal command"),
          (r"\bcurl\b|\bwget\b", "network fetch command"),
          (r"\beval\b", "eval usage"),
          (r"\bsudo\b", "sudo usage"),
          (r"\|\s*(ba)?sh\b", "piping into a shell"),
          (r"chmod\s+777", "world-writable chmod")]
def transform(lines, a):
    out = []
    if not lines or not lines[0].startswith("#!"):
        out.append("line 1: missing shebang")
    for i, ln in enumerate(lines, 1):
        for pat, label in CHECKS:
            if re.search(pat, ln):
                out.append("line %d: %s" % (i, label))
    return out or ["no risky patterns found"]

def main():
    p = argparse.ArgumentParser(description='Scan a shell script for risky patterns (report only, never runs it).')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    result = transform(read_input(a).splitlines(), a)
    emit(a, "\n".join(result))

if __name__ == "__main__":
    main()
