#!/usr/bin/env python3
"""Extract action lines (TODO/@owner/action:) from meeting notes text."""
import argparse,re,sys
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("file",nargs="?",help="notes file; stdin if omitted")
    a=p.parse_args(); text=open(a.file,encoding="utf-8").read() if a.file else sys.stdin.read()
    found=0
    for line in text.splitlines():
        if re.search(r"\b(TODO|ACTION)\b|@\w+",line):
            found+=1; print(line.strip())
    print(f"{found} candidate action line(s); confirm owner and date for each")
    return 0
if __name__=="__main__": raise SystemExit(main())
