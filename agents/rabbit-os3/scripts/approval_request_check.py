#!/usr/bin/env python3
"""Check an approval request contains action, recipient, total, timing, terms and evidence.

Original utility for the rabbit OS3 reference (MIT). Safe, offline,
standard library only; read-only unless an output path is given.
"""

import argparse, sys
CHECKS={"action":("action","approve"),"recipient":("recipient","merchant","to:"),"total":("total","cost","amount"),"timing":("date","time","timezone"),"cancellation":("cancel","refund"),"evidence":("evidence","confirmation","receipt")}
def main():
    p=argparse.ArgumentParser(description="Check completeness of an approval request"); p.add_argument("file"); a=p.parse_args()
    t=open(a.file,encoding="utf-8").read().lower(); missing=[k for k,v in CHECKS.items() if not any(x in t for x in v)]
    print("missing:",", ".join(missing) if missing else "none")
    return 1 if missing else 0
if __name__=="__main__": sys.exit(main())
