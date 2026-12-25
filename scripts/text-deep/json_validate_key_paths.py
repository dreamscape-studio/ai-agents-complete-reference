#!/usr/bin/env python3
"""Validate JSON text and list every key path with its value type

Usage: python3 json_validate_key_paths.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Source: original
Licence: MIT
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse
import math
import re
import statistics
from collections import Counter
from datetime import date, timedelta


def run(a):
    import json
    try: data=json.loads(a.json)
    except json.JSONDecodeError as e: return f"invalid JSON: {e}"
    rows=[]
    def walk(node,path):
        rows.append(f"{path or '$'}: {type(node).__name__}")
        if isinstance(node,dict):
            for k,v in node.items(): walk(v,f"{path}.{k}" if path else k)
        elif isinstance(node,list):
            for idx,v in enumerate(node): walk(v,f"{path}[{idx}]")
    walk(data,"")
    return "\n".join(rows)


def main():
    p = argparse.ArgumentParser(description='Validate JSON text and list every key path with its value type')
    p.add_argument("--json", type=str, default='{"user": {"name": "Ada", "tags": ["a", "b"]}, "active": true}', help='JSON text')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
