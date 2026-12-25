#!/usr/bin/env python3
# json_ld_extract.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 json_ld_extract.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Extract and validate JSON-LD blocks from a saved HTML file.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
import json, re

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

def transform(text, a):
    blocks = re.findall(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>',
                        text, re.I | re.S)
    if not blocks:
        return "no JSON-LD blocks"
    out = []
    for i, block in enumerate(blocks, 1):
        try:
            data = json.loads(block)
            kind = data.get("@type", "(no @type)") if isinstance(data, dict) else type(data).__name__
            out.append("block %d: valid, @type=%s" % (i, kind))
        except json.JSONDecodeError as e:
            out.append("block %d: invalid JSON (%s)" % (i, e))
    return "\n".join(out)

def main():
    p = argparse.ArgumentParser(description='Extract and validate JSON-LD blocks from a saved HTML file.')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, transform(read_input(a), a))

if __name__ == "__main__":
    main()
