#!/usr/bin/env python3
# url_parse_report.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 url_parse_report.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Parse a URL string into scheme, host, port, path, query and fragment (offline).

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

PATTERN = re.compile(r"^(?:(?P<scheme>[a-zA-Z][\w+.-]*)://)?"
                     r"(?:(?P<host>[^/:?#]+)(?::(?P<port>\d+))?)?"
                     r"(?P<path>/[^?#]*)?(?:\?(?P<query>[^#]*))?(?:#(?P<fragment>.*))?$")
def run(a):
    m = PATTERN.match(a.url.strip())
    if not m:
        raise SystemExit("error: could not parse URL")
    g = m.groupdict()
    return "\n".join("%s: %s" % (k, g[k] or "(none)")
                     for k in ("scheme", "host", "port", "path", "query", "fragment"))

def main():
    p = argparse.ArgumentParser(description='Parse a URL string into scheme, host, port, path, query and fragment (offline).')
    p.add_argument("url", help="URL to parse, e.g. https://example.com:8080/a?b=1#top")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
