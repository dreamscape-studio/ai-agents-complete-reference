"""Analyse a CSV approval log: date,bot,action,decision (allow-once/allow-always/deny)."""
import argparse, csv, sys
from collections import Counter
def main():
    p=argparse.ArgumentParser(description="Summarise approval decisions and flag standing grants for review.")
    p.add_argument("csv_file",help="CSV with columns date,bot,action,decision")
    a=p.parse_args()
    rows=list(csv.DictReader(open(a.csv_file,newline="",encoding="utf-8")))
    if not rows: print("No rows."); return 0
    print("Decisions:",dict(Counter(r["decision"].strip().lower() for r in rows)))
    print("By bot:",dict(Counter(r["bot"].strip() for r in rows)))
    always=[r for r in rows if r["decision"].strip().lower()=="allow-always"]
    risky=[r for r in always if any(k in r["action"].lower() for k in ("send","pay","buy","book","delete","transfer"))]
    print(f"Standing grants: {len(always)}; involving send/spend/delete words: {len(risky)}")
    for r in risky: print(f"  REVIEW {r['date']} {r['bot']}: {r['action']}")
    return 0
if __name__=="__main__": sys.exit(main())
