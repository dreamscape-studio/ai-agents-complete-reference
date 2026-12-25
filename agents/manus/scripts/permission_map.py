#!/usr/bin/env python3
# Build a Manus Studio permission map; overlapping folders are conflicts.
import argparse
def parse(s): return [x.strip() for x in s.split(",") if x.strip()]
def main():
    p=argparse.ArgumentParser(description="Print a desktop permission map and flag folder conflicts.")
    p.add_argument("--read",default="projects/briefs,projects/data")
    p.add_argument("--write",default="projects/output")
    p.add_argument("--exclude",default="credentials,personal,keys")
    a=p.parse_args()
    read,write,exclude=parse(a.read),parse(a.write),parse(a.exclude)
    print("# Desktop permission map")
    print("Readable:",", ".join(read)); print("Writable:",", ".join(write)); print("Never touch:",", ".join(exclude))
    conflicts=(set(read)|set(write))&set(exclude)
    if conflicts: print("CONFLICT - excluded folders also granted:",", ".join(sorted(conflicts)))
    else: print("No conflicts. Credential/key locations must stay in the excluded list.")
if __name__=="__main__": main()
