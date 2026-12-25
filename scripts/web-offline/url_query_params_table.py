#!/usr/bin/env python3
# url_query_params_table.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 url_query_params_table.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""List query parameters of a URL string as a table (offline).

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

def run(a):
    query = a.url.split("?", 1)[1].split("#", 1)[0] if "?" in a.url else ""
    if not query:
        return "no query parameters"
    lines = []
    for pair in query.split("&"):
        key, _, value = pair.partition("=")
        lines.append("%s\t%s" % (key, value))
    return "\n".join(lines)

def main():
    p = argparse.ArgumentParser(description='List query parameters of a URL string as a table (offline).')
    p.add_argument("url", help="URL with a query string")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
