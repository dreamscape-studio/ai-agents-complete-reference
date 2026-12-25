#!/usr/bin/env python3
"""Flag dated facts in Markdown older than a threshold."""
import argparse,sys

import datetime,os,re
DATE=re.compile(r"(20\d\d)-(\d\d)-(\d\d)")
def main():
    p=argparse.ArgumentParser(description="List ISO dates in Markdown older than --max-age-days.")
    p.add_argument("directory"); p.add_argument("--max-age-days",type=int,default=90)
    p.add_argument("--today",default=datetime.date.today().isoformat())
    a=p.parse_args(); today=datetime.date.fromisoformat(a.today); stale=0
    for base,_,files in os.walk(a.directory):
        for fn in files:
            if not fn.endswith(".md"): continue
            path=os.path.join(base,fn)
            for i,line in enumerate(open(path,encoding="utf-8"),1):
                for y,m,d in DATE.findall(line):
                    age=(today-datetime.date(int(y),int(m),int(d))).days
                    if age>a.max_age_days: print(f"{path}:{i} age={age}d {line.strip()[:100]}"); stale+=1
    print(f"stale_mentions={stale}",file=sys.stderr)
if __name__=="__main__": main()
