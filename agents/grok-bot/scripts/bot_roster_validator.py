"""Validate a JSON Bot roster: [{"name":..,"job":..,"exclusions":..,"owner":..}]."""
import argparse, json, sys
def main():
    p=argparse.ArgumentParser(description="Check a Bot roster for missing scope fields and duplicate names.")
    p.add_argument("json_file",help="JSON list of Bot objects")
    a=p.parse_args()
    bots=json.load(open(a.json_file,encoding="utf-8"))
    problems=[]; seen=set()
    for i,b in enumerate(bots):
        for field in ("name","job","exclusions","owner"):
            if not str(b.get(field,"")).strip(): problems.append(f"entry {i}: missing {field}")
        name=str(b.get("name","")).strip().lower()
        if name in seen: problems.append(f"duplicate Bot name: {b.get('name')}")
        seen.add(name)
    print(f"{len(bots)} Bots checked.")
    if problems:
        print("\n".join("PROBLEM "+x for x in problems)); return 1
    print("Roster complete. Reminder: separate Bots share one computer and sign-ins; names are not a security boundary.")
    return 0
if __name__=="__main__": sys.exit(main())
