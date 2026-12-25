#!/usr/bin/env python3
"""Check evidence CSV: task,confirmation,provider,total,checked_at_source.
Flags rows missing confirmation or source check."""
import argparse, csv, sys
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("csv_file")
    a=p.parse_args(); bad=0
    with open(a.csv_file,newline="",encoding="utf-8") as f:
        for n,row in enumerate(csv.DictReader(f),2):
            missing=[k for k in ("confirmation","provider","checked_at_source")
                     if not (row.get(k) or "").strip()]
            if missing:
                print(f"line {n} {row.get('task','?')}: missing {', '.join(missing)}"); bad+=1
    print(f"incomplete: {bad}"); return 1 if bad else 0
if __name__=="__main__": sys.exit(main())
