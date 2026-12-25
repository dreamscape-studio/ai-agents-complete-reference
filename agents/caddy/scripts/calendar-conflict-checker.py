#!/usr/bin/env python3
"""Report overlaps in a CSV of events (name,start,end ISO times). Original MIT-licensed helper for the Caddy reference; stdlib only, no network."""
import argparse,csv,sys
from datetime import datetime
def main():
    p=argparse.ArgumentParser(description="Find overlapping events in CSV with name,start,end columns.")
    p.add_argument("file",help="CSV file path"); a=p.parse_args()
    rows=list(csv.DictReader(open(a.file,encoding="utf-8")))
    ev=sorted((datetime.fromisoformat(r["start"]),datetime.fromisoformat(r["end"]),r["name"]) for r in rows)
    found=0
    for i in range(len(ev)):
        for j in range(i+1,len(ev)):
            if ev[j][0]<ev[i][1]: print(f"CONFLICT: {ev[i][2]} overlaps {ev[j][2]}"); found+=1
    print(f"{found} conflict(s) among {len(ev)} events"); return 0
if __name__=="__main__": raise SystemExit(main())
