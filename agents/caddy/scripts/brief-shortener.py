#!/usr/bin/env python3
"""Trim a brief to a maximum number of lines, keeping priority lines first. Original MIT-licensed helper for the Caddy reference; stdlib only, no network."""
import argparse,sys
def main():
    p=argparse.ArgumentParser(description="Trim stdin brief to --max lines, keeping lines marked ! first.")
    p.add_argument("--max",type=int,default=8); a=p.parse_args()
    lines=[l.rstrip() for l in sys.stdin if l.strip()]
    ordered=[l for l in lines if l.startswith("!")]+[l for l in lines if not l.startswith("!")]
    print("\n".join(ordered[:a.max])); return 0
if __name__=="__main__": raise SystemExit(main())
