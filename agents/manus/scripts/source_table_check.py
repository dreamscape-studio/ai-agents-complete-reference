#!/usr/bin/env python3
# Check CSV source table: claim,source,date,link,verdict
import argparse,csv,io
DEMO="claim,source,date,link,verdict\nPrice tier exists,Vendor pricing page,2026-12-25,https://example.invalid,verified\nUnlimited tasks,Blog post,, ,NOT VERIFIED\n"
def main():
    p=argparse.ArgumentParser(description="Flag source-table rows missing date, link or verdict.")
    p.add_argument("csvfile",nargs="?",help="CSV file (demo data if omitted)")
    a=p.parse_args()
    text=open(a.csvfile,encoding="utf-8").read() if a.csvfile else DEMO
    problems=0
    for i,r in enumerate(csv.DictReader(io.StringIO(text)),2):
        missing=[f for f in ("source","date","link","verdict") if not (r.get(f) or "").strip()]
        if missing:
            problems+=1; print(f"line {i}: {r.get('claim','?')} missing {', '.join(missing)}")
    print("OK: every row complete" if not problems else f"{problems} row(s) need attention; mark unconfirmable claims NOT VERIFIED")
if __name__=="__main__": main()
