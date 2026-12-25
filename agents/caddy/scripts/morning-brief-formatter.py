#!/usr/bin/env python3
"""Format meetings/tasks/messages lines into a capped morning brief. Original MIT-licensed helper for the Caddy reference; stdlib only, no network."""
import argparse,sys
def main():
    p=argparse.ArgumentParser(description="Format stdin lines prefixed M:/T:/P: into a capped morning brief.")
    p.add_argument("--max-lines",type=int,default=10); a=p.parse_args()
    groups={"M":"Meetings","T":"Tasks","P":"Priority messages"}; out=[]
    data={k:[] for k in groups}
    for line in sys.stdin:
        line=line.strip()
        if len(line)>2 and line[1]==":" and line[0] in data: data[line[0]].append(line[2:].strip())
    for k,title in groups.items():
        if data[k]: out.append(title+":"); out += ["- "+x for x in data[k]]
    print("\n".join(out[:a.max_lines]) or "Nothing scheduled."); return 0
if __name__=="__main__": raise SystemExit(main())
