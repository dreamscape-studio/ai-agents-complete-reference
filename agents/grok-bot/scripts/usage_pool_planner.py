"""Plan Bot work against a shared weekly usage pool (units are your own estimates)."""
import argparse, sys
def main():
    p=argparse.ArgumentParser(description="Allocate estimated usage units to Bot tasks, protecting critical work first.")
    p.add_argument("--capacity",type=float,required=True,help="total pool units available this week (your estimate)")
    p.add_argument("--headroom",type=float,default=0.15,help="fraction kept free for urgent work (default 0.15)")
    p.add_argument("--task",action="append",required=True,metavar="NAME:UNITS:VALUE:PROTECTED",
                   help="repeatable; VALUE is 1-5, PROTECTED is yes or no, e.g. reporter:20:5:yes")
    a=p.parse_args()
    tasks=[]
    for raw in a.task:
        parts=raw.rsplit(":",3)
        if len(parts)!=4: p.error(f"bad --task {raw!r}, expected NAME:UNITS:VALUE:PROTECTED")
        name,units,value,prot=parts
        tasks.append((name,float(units),int(value),prot.lower() in ("yes","y","true")))
    budget=a.capacity*(1-a.headroom)
    tasks.sort(key=lambda t:(not t[3],-t[2]/max(t[1],0.01)))
    used=0.0
    for name,units,value,prot in tasks:
        fits=used+units<=budget
        if fits: used+=units
        print(f"{'SCHEDULE' if fits else 'DEFER   '} {name}: {units:g} units, value {value}{', protected' if prot else ''}")
    print(f"Planned {used:g} of {budget:g} usable units; headroom kept {a.capacity*a.headroom:g}.")
    return 0
if __name__=="__main__": sys.exit(main())
