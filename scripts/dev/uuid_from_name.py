#!/usr/bin/env python3
# uuid_from_name.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 uuid_from_name.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Generate a deterministic UUIDv5 from a namespace and a name.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
import uuid

def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def run(a):
    ns = {"dns": uuid.NAMESPACE_DNS, "url": uuid.NAMESPACE_URL,
          "oid": uuid.NAMESPACE_OID, "x500": uuid.NAMESPACE_X500}[a.namespace]
    return str(uuid.uuid5(ns, a.name))

def main():
    p = argparse.ArgumentParser(description='Generate a deterministic UUIDv5 from a namespace and a name.')
    p.add_argument("--name", required=True, help="Name to hash into a UUID")
    p.add_argument("--namespace", choices=["dns", "url", "oid", "x500"], default="dns",
                   help="Standard namespace (default dns)")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
