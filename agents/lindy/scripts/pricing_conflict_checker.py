#!/usr/bin/env python3
"""Compare two quoted Lindy plans (e.g. homepage vs pricing page) field by field."""
import argparse,json
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--plan-a",required=True,help='JSON e.g. {"name":"Team","price":49.99,"credits":5000}')
    p.add_argument("--plan-b",required=True)
    a=p.parse_args(); x=json.loads(a.plan_a); y=json.loads(a.plan_b)
    for k in sorted(set(x)|set(y)):
        mark="same" if x.get(k)==y.get(k) else "DIFFERS"
        print(f"{k}: {x.get(k)!r} vs {y.get(k)!r} [{mark}]")
    for d in (x,y):
        if d.get("price") and d.get("credits"):
            print(f"{d.get('name','plan')}: {d['credits']/d['price']:.1f} credits per currency unit")
    print("Verify the real figures in workspace Billing/checkout before paying.")
    return 0
if __name__=="__main__": raise SystemExit(main())
