#!/usr/bin/env python3
"""Check recipients CSV (recipient,channel) against allowlist text file
(one recipient per line, # comments allowed). Anything not allowed is flagged."""
import argparse, csv, sys
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("recipients_csv"); p.add_argument("allowlist_txt")
    a=p.parse_args()
    allowed={l.strip().lower() for l in open(a.allowlist_txt,encoding="utf-8")
             if l.strip() and not l.startswith("#")}
    bad=0
    with open(a.recipients_csv,newline="",encoding="utf-8") as f:
        for row in csv.DictReader(f):
            r=row["recipient"].strip()
            if r.lower() not in allowed:
                print(f"NOT ALLOWLISTED {r} via {row.get('channel','?')}"); bad+=1
    print(f"flagged: {bad}"); return 1 if bad else 0
if __name__=="__main__": sys.exit(main())
