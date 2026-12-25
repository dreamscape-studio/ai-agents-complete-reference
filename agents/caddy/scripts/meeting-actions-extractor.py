#!/usr/bin/env python3
"""Extract lines containing an owner marker '@name' from meeting notes. Original MIT-licensed helper for the Caddy reference; stdlib only, no network."""
import argparse,re,sys
def main():
    p=argparse.ArgumentParser(description="Extract action lines with @owner and optional date from stdin notes.")
    p.parse_args()
    for line in sys.stdin:
        m=re.search(r"@(\w+)",line)
        if m:
            d=re.search(r"\d{4}-\d{2}-\d{2}",line)
            print(f"owner={m.group(1)} date={d.group(0) if d else 'MISSING'} :: {line.strip()}")
    return 0
if __name__=="__main__": raise SystemExit(main())
