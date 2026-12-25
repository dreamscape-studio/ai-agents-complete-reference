#!/usr/bin/env python3
"""Summarise a Hark usage log CSV to inform free/Pro2/Pro3 decisions.

Stdlib-only local helper for Hark Pro users. No network, no credentials,
no destructive actions. Original MIT-licensed content for this reference.
"""

import argparse,csv,sys
from collections import Counter
def main():
    p=argparse.ArgumentParser(description="Summarise usage CSV (date,task_type,limit_hit) by task type")
    p.add_argument("file"); a=p.parse_args(); total=Counter(); hits=Counter()
    for row in csv.DictReader(open(a.file,encoding="utf-8")):
        total[row["task_type"]]+=1
        if row.get("limit_hit","").strip().lower() in ("yes","y","true"): hits[row["task_type"]]+=1
    for t in sorted(total,key=total.get,reverse=True):
        print(f"{t}: tasks={total[t]} limit_hits={hits[t]} ({100*hits[t]/total[t]:.0f}%)")
    print("Exact quotas are unpublished; decide tiers from this log, not marketing multiples.")
    return 0
if __name__=="__main__": sys.exit(main())
