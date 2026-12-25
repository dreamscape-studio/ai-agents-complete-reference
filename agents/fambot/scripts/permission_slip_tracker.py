#!/usr/bin/env python3
"""Permission Slip Tracker — Fambot family-logistics utility.

Read a CSV of permission slips and list them by due date with overdue flags
Original work for AI Agents - Complete - Reference, MIT licence.
Safety: standard library only, local files or arguments only, read-only,
stdout only, no network, no secrets, deletes nothing.
Usage: python3 permission_slip_tracker.py --help
"""
import argparse, csv, datetime, sys
def main():
    p=argparse.ArgumentParser(description="List permission slips from CSV by due date. Columns: slip,child,due,signed (yes/no).")
    p.add_argument("file"); p.add_argument("--today",default=datetime.date.today().isoformat(),help="reference date YYYY-MM-DD")
    a=p.parse_args(); today=datetime.date.fromisoformat(a.today)
    rows=list(csv.DictReader(open(a.file,encoding="utf-8")))
    def due(r):
        try: return datetime.date.fromisoformat(r["due"].strip())
        except Exception: return datetime.date.max
    for r in sorted(rows,key=due):
        d=due(r); signed=r.get("signed","").strip().lower() in ("yes","y","true","done")
        flag="SIGNED" if signed else ("OVERDUE" if d<today else f"due in {(d-today).days} day(s)")
        print(f"{r.get('due','?'):12} {r.get('child','?'):15} {r.get('slip','?'):40} {flag}")
    open_rows=[r for r in rows if r.get("signed","").strip().lower() not in ("yes","y","true","done")]
    print(f"# {len(open_rows)} open slip(s) of {len(rows)}")
if __name__=="__main__": main()
