#!/usr/bin/env python3
"""Fill [bracketed] variables in a prompt template from key=value arguments."""
import argparse, re, sys
def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("template", help="file containing [variables]")
    p.add_argument("values", nargs="*", help="key=value pairs")
    a = p.parse_args()
    text = open(a.template, encoding="utf-8").read()
    vals = dict(v.split("=",1) for v in a.values)
    missing = []
    def repl(m):
        key = m.group(1)
        if key in vals: return vals[key]
        missing.append(key); return m.group(0)
    print(re.sub(r"\[([^\]]+)\]", repl, text))
    if missing:
        print(f"Unfilled: {sorted(set(missing))}", file=sys.stderr); return 1
    return 0
if __name__ == "__main__":
    raise SystemExit(main())
