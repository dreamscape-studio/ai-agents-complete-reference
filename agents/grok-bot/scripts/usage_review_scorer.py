"""Score Bots from CSV: bot,tasks,used_outputs,minutes_saved,units. Flags cut candidates."""
import argparse, csv, sys
def main():
    p=argparse.ArgumentParser(description="Rank Bots by used output and time saved per usage unit.")
    p.add_argument("csv_file")
    a=p.parse_args(); rows=[]
    for r in csv.DictReader(open(a.csv_file,newline="",encoding="utf-8")):
        tasks=int(r["tasks"]); used=int(r["used_outputs"]); mins=float(r["minutes_saved"]); units=float(r["units"])
        score=(mins/max(units,0.01))*(used/max(tasks,1))
        rows.append((score,r,used,tasks))
    for score,r,used,tasks in sorted(rows,reverse=True):
        verdict="KEEP" if used>0 and score>=1 else "REVIEW/CUT"
        print(f"{verdict:10s} {r['bot']}: {used}/{tasks} outputs used, score {score:.2f} min/unit adjusted")
    return 0
if __name__=="__main__": sys.exit(main())
