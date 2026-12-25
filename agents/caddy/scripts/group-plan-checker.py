#!/usr/bin/env python3
"""Check group plan lines 'job | owner | date' for missing owners/dates. Original MIT-licensed helper for the Caddy reference; stdlib only, no network."""
import argparse,sys
def main():
    p=argparse.ArgumentParser(description="Flag group-plan lines missing owner or date (job | owner | YYYY-MM-DD).")
    p.parse_args(); bad=0
    for line in sys.stdin:
        if not line.strip(): continue
        parts=[x.strip() for x in line.split("|")]
        if len(parts)<3 or not parts[1] or not parts[2]: print("INCOMPLETE:",line.strip()); bad+=1
    print(f"{bad} incomplete line(s)"); return 0
if __name__=="__main__": raise SystemExit(main())
