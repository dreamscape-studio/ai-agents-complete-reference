"""Check JSON routines: [{"name":..,"bot":..,"per_week":n,"units_each":n,"read":true}]."""
import argparse, json, sys
def main():
    p=argparse.ArgumentParser(description="Estimate weekly pool load per routine and flag unread routines.")
    p.add_argument("json_file"); p.add_argument("--capacity",type=float,help="weekly pool units, if you estimate them")
    a=p.parse_args(); routines=json.load(open(a.json_file,encoding="utf-8")); total=0.0
    for r in sorted(routines,key=lambda x:-x["per_week"]*x["units_each"]):
        load=r["per_week"]*r["units_each"]; total+=load
        flag="" if r.get("read",True) else "  <-- output unread: cut candidate"
        print(f"{r['name']} ({r['bot']}): {r['per_week']}x/week, {load:g} units/week{flag}")
    print(f"Total routine load: {total:g} units/week"+(f" of {a.capacity:g} capacity ({100*total/a.capacity:.0f}%)" if a.capacity else ""))
    return 0
if __name__=="__main__": sys.exit(main())
