#!/usr/bin/env python3
"""Parse a reminder line like '2026-12-26 09:00 call dentist | bring form' into JSON fields. Original MIT-licensed helper for the Caddy reference; stdlib only, no network."""
import argparse,json,re,sys
def main():
    p=argparse.ArgumentParser(description="Parse a reminder line into date, time, action and context JSON.")
    p.add_argument("text",nargs="?",help="e.g. '2026-12-26 09:00 call dentist | bring form'"); a=p.parse_args()
    s=a.text or sys.stdin.read().strip()
    m=re.match(r"(\d{4}-\d{2}-\d{2})\s+(\d{2}:\d{2})\s+(.+)",s)
    if not m: print(json.dumps({"error":"expected YYYY-MM-DD HH:MM action [| context]"})); return 1
    action,_,ctx=m.group(3).partition("|")
    print(json.dumps({"date":m.group(1),"time":m.group(2),"action":action.strip(),"context":ctx.strip()},indent=2)); return 0
if __name__=="__main__": raise SystemExit(main())
