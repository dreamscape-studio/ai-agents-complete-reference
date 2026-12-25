#!/usr/bin/env python3
"""Sort tasks by urgency/importance scores into quadrants. Original MIT-licensed helper for the Caddy reference; stdlib only, no network."""
import argparse,sys
def main():
    p=argparse.ArgumentParser(description="Bucket stdin lines 'task,urgency,importance' (1-5) into quadrants.")
    p.parse_args()
    for line in sys.stdin:
        parts=[x.strip() for x in line.rsplit(",",2)]
        if len(parts)!=3: continue
        u,i=int(parts[1]),int(parts[2])
        q="do-now" if u>=3 and i>=3 else "schedule" if i>=3 else "delegate" if u>=3 else "drop"
        print(f"{q}\t{parts[0]}")
    return 0
if __name__=="__main__": raise SystemExit(main())
