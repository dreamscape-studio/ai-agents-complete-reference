#!/usr/bin/env python3
# http_status_lookup.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 http_status_lookup.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Look up the meaning of an HTTP status code from a built-in table.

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

CODES = {100:"Continue",101:"Switching Protocols",200:"OK",201:"Created",202:"Accepted",
204:"No Content",301:"Moved Permanently",302:"Found",304:"Not Modified",307:"Temporary Redirect",
308:"Permanent Redirect",400:"Bad Request",401:"Unauthorized",403:"Forbidden",404:"Not Found",
405:"Method Not Allowed",408:"Request Timeout",409:"Conflict",410:"Gone",413:"Payload Too Large",
418:"I'm a teapot",422:"Unprocessable Entity",429:"Too Many Requests",500:"Internal Server Error",
501:"Not Implemented",502:"Bad Gateway",503:"Service Unavailable",504:"Gateway Timeout"}
def run(a):
    meaning = CODES.get(a.code, "(not in built-in table)")
    family = {1:"informational",2:"success",3:"redirection",4:"client error",5:"server error"}
    return "%d %s (%s)" % (a.code, meaning, family.get(a.code // 100, "unknown family"))

def main():
    p = argparse.ArgumentParser(description='Look up the meaning of an HTTP status code from a built-in table.')
    p.add_argument("code", type=int, help="HTTP status code, e.g. 404")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
