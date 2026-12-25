"""Build a complete delegation brief for a named Bot from command-line fields."""
import argparse, sys
def main():
    p=argparse.ArgumentParser(description="Print a delegation brief with approval gate and evidence fields.")
    p.add_argument("--bot",required=True); p.add_argument("--goal",required=True)
    p.add_argument("--constraints",default=""); p.add_argument("--budget",default="")
    p.add_argument("--evidence",default="confirmation details I can verify")
    p.add_argument("--fallback",default="stop and report the two closest options")
    p.add_argument("--report-by",default="")
    a=p.parse_args()
    print(f"Bot: {a.bot}\nGoal: {a.goal}")
    if a.constraints: print(f"Constraints: {a.constraints}")
    if a.budget: print(f"Budget ceiling: {a.budget}")
    print("Approval gate: ask allow once before sending, spending, booking, or changing accounts.")
    print(f"Evidence of done: {a.evidence}\nFallback: {a.fallback}")
    if a.report_by: print(f"Report by: {a.report_by}")
    return 0
if __name__=="__main__": sys.exit(main())
