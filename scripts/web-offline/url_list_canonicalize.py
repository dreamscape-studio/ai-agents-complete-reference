#!/usr/bin/env python3
# url_list_canonicalize.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 url_list_canonicalize.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Canonicalise a list of URLs: lowercase host, drop tracking params, sort query.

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

TRACKING = {"utm_source", "utm_medium", "utm_campaign", "utm_term", "utm_content",
            "fbclid", "gclid", "mc_cid", "mc_eid"}
def canonical(url):
    m = re.match(r"^(https?)://([^/:?#]+)(:\d+)?([^?#]*)?(?:\?([^#]*))?(?:#.*)?$", url.strip(), re.I)
    if not m:
        return url.strip()
    scheme, host, port, path, query = m.groups()
    params = []
    if query:
        for pair in query.split("&"):
            key = pair.split("=", 1)[0]
            if key.lower() not in TRACKING:
                params.append(pair)
    params.sort()
    out = "%s://%s%s%s" % (scheme.lower(), host.lower(), port or "", path or "/")
    if params:
        out += "?" + "&".join(params)
    return out
def transform(lines, a):
    return [canonical(ln) for ln in lines if ln.strip()]

def main():
    p = argparse.ArgumentParser(description='Canonicalise a list of URLs: lowercase host, drop tracking params, sort query.')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    result = transform(read_input(a).splitlines(), a)
    emit(a, "\n".join(result))

if __name__ == "__main__":
    main()
