"""Reconcile two CSVs: row counts and numeric column totals before/after cleanup."""
import argparse, csv, sys
def load(path):
    rows=list(csv.DictReader(open(path,newline="",encoding="utf-8"))); return rows
def main():
    p=argparse.ArgumentParser(description="Compare row counts and totals of original vs cleaned CSV.")
    p.add_argument("original"); p.add_argument("cleaned")
    p.add_argument("--total-column",action="append",required=True,help="repeatable numeric column to total")
    a=p.parse_args(); orig, clean = load(a.original), load(a.cleaned)
    print(f"Rows: original {len(orig)}, cleaned {len(clean)}, difference {len(clean)-len(orig)}")
    ok=True
    for col in a.total_column:
        def total(rows):
            s=0.0
            for r in rows:
                try: s+=float(str(r.get(col,"")).replace(",","") or 0)
                except ValueError: pass
            return s
        o,c=total(orig),total(clean)
        print(f"{col}: original {o:,.2f}, cleaned {c:,.2f}, difference {c-o:,.2f}")
        if abs(c-o)>0.005: ok=False
    print("Reconciled." if ok else "TOTALS DIFFER: investigate before trusting the cleaned file.")
    return 0 if ok else 1
if __name__=="__main__": sys.exit(main())
