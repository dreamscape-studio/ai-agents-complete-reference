#!/usr/bin/env python3
"""Extract ISO and written dates from message text. Original MIT-licensed helper for the Caddy reference; stdlib only, no network."""
import argparse,re,sys
def main():
    p=argparse.ArgumentParser(description="Extract dates (YYYY-MM-DD and '12 Jan 2027') from stdin text.")
    p.parse_args(); text=sys.stdin.read()
    found=re.findall(r"\d{4}-\d{2}-\d{2}",text)+re.findall(r"\d{1,2} (?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* \d{4}",text)
    print("\n".join(found) or "no dates found"); return 0
if __name__=="__main__": raise SystemExit(main())
